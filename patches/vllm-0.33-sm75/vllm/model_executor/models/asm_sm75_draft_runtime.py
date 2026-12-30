"""SM75-only DFlash2 accuracy adapter for the upstream 0.33 runner.

Keep upstream scheduling, candidate walk, cache insertion and weight loading.
Reuse the already-tested 0.21 range-preserving arithmetic, not its old runner.
"""
import os
from types import MethodType

import torch


def _norm(original, scale=256.0):
    from .asm_sm75_draft_math import DFlashSM70RMSNorm
    result = DFlashSM70RMSNorm(original.weight.numel(), original.variance_epsilon,
                             original.weight.dtype, residual_scale=scale)
    result.weight = original.weight  # Preserve the registered loading target.
    return result


def _attention(self, positions, hidden_states):
    qkv, _ = self.qkv_proj(hidden_states)
    q, k, v = qkv.split([self.q_size, self.kv_size, self.kv_size], dim=-1)
    q = self.q_norm(q.reshape(-1, self.num_heads, self.head_dim)).reshape(q.shape)
    k = self.k_norm(k.reshape(-1, self.num_kv_heads, self.head_dim)).reshape(k.shape)
    q, k = self.rotary_emb(positions, q, k)
    if self.v_scale is not None:
        v = v * self.v_scale
    output = self.attn(q, k, v)
    return self.o_proj(output / 256.0)[0]


def _layer(self, positions, hidden_states, residual):
    if residual is None:
        residual = hidden_states.float()
        hidden_states = self.input_layernorm(hidden_states)
    else:
        hidden_states, residual = self.input_layernorm(hidden_states, residual)
    hidden_states, coefficients = self.attention_conv.prepare(hidden_states)
    hidden_states = self.self_attn(positions, hidden_states)
    hidden_states = self.attention_conv.finish(hidden_states, coefficients)
    hidden_states, residual = self.post_attention_layernorm(hidden_states, residual)
    hidden_states, coefficients = self.mlp_conv.prepare(hidden_states)
    hidden_states = self.mlp(hidden_states)
    return self.mlp_conv.finish(hidden_states, coefficients), residual


def _combine(self, hidden_states):
    from .asm_sm75_draft_math import asm_scaled_half
    if not self.model.use_aux_hidden_state:
        raise RuntimeError("SM75 safe DFlash2 requires auxiliary hidden states")
    if hidden_states.shape[-1] != self.model.fc.input_size:
        raise RuntimeError("SM75 DFlash2 target/draft hidden feature mismatch")
    return self.model.fc(asm_scaled_half(hidden_states, 32.0))


def _project(self, context_states, num_ctx, num_layers, num_kv_heads, head_dim):
    from .asm_sm75_draft_math import asm_context_norm
    normalized = asm_context_norm(context_states, self._hidden_norm_weight,
                                  self._rms_norm_eps, 32.0)
    # Packed GPTQ projection must run through its quant method, never F.linear.
    layer_kv = []
    for proj, q_size in zip(self._context_qkv_projs, self._context_q_sizes, strict=True):
        qkv, _ = proj(normalized)
        layer_kv.append(qkv[:, q_size:].view(num_ctx, 2, num_kv_heads, head_dim))
    all_kv = torch.stack(layer_kv, dim=1).permute(2, 1, 0, 3, 4).contiguous()
    return all_kv[0], all_kv[1]


def _normalize_k(self, all_k):
    from .asm_sm75_draft_math import dflash_layered_rms_norm_sm70
    return dflash_layered_rms_norm_sm70(all_k, self._k_norm_weights, self._rms_norm_eps)


def _selector(self, candidate_ids, unary_logits, hidden_states, anchor_token_ids):
    # Keep edge accumulation FP32: FP16 products can overflow even when every
    # table entry is finite. Candidate ids/walk/order remain upstream.
    hidden = self.hidden_projection(hidden_states).float()
    successors = self.successor_codebook[candidate_ids].float()
    predecessors = torch.cat((anchor_token_ids[:, None, None].expand(-1, 1, self.top_k),
                              candidate_ids[:, :-1]), dim=1)
    predecessors = self.predecessor_codebook[predecessors].float()
    return unary_logits.float()[:, :, None] + torch.einsum(
        "blpr,blcr->blpc", predecessors * hidden[:, :, None], successors)


def _debug_hook(name):
    seen = [0]
    def hook(module, inputs, output):
        tensors = output if isinstance(output, tuple) else (output,)
        for index, value in enumerate(tensors):
            if isinstance(value, torch.Tensor) and value.is_floating_point() and value.numel():
                finite = bool(torch.isfinite(value).all())
                if seen[0] < 2 or not finite:
                    print(f"ASM033_DRAFT_TRACE {name}[{index}] dtype={value.dtype} "
                          f"shape={tuple(value.shape)} finite={finite} "
                          f"max_abs={value.float().abs().max().item()}", flush=True)
                if not finite:
                    raise RuntimeError("Nonfinite DFlash2 intermediate: " + name)
        seen[0] += 1
    return hook


def configure(pipe, config):
    if os.environ.get("ASM_VLLM033_SM75") != "1" or torch.cuda.get_device_capability() != (7, 5):
        return
    mode = os.environ.get("ASM_VLLM033_SM75_DRAFT_MATH", "stock")
    if mode not in ("stock", "safe"):
        raise RuntimeError("Unknown SM75 draft arithmetic mode")
    if mode == "safe":
        if config.model_config.dtype != torch.float16:
            raise RuntimeError("SM75 DFlash2 safe math requires FP16 transport")
        from .asm_sm75_draft_math import DFlashSM70MLP
        model = pipe.model
        model.hidden_norm = _norm(model.hidden_norm, 1.0)
        model.norm = _norm(model.norm)
        model._project_context_kv = MethodType(_project, model)
        model._normalize_context_k = MethodType(_normalize_k, model)
        pipe.combine_hidden_states = MethodType(_combine, pipe)
        for layer in model.layers:
            layer.input_layernorm = _norm(layer.input_layernorm)
            layer.post_attention_layernorm = _norm(layer.post_attention_layernorm)
            layer.mlp = DFlashSM70MLP(layer.mlp)
            layer.mlp._asm_sync_scales = True
            layer.self_attn.forward = MethodType(_attention, layer.self_attn)
            layer.forward = MethodType(_layer, layer)
        model.candidate_selector.forward = MethodType(_selector, model.candidate_selector)
        print("ASM033_DFLASH_SAFE_MATH FP32 residual/BF16 rounding; FP16 transport; "
              "TP scales synchronized; FP32 selector edges", flush=True)
    if os.environ.get("ASM_VLLM033_SM75_DRAFT_DEBUG") == "1":
        if not config.model_config.enforce_eager:
            raise RuntimeError("Draft tensor diagnostics require enforce_eager")
        for name, module in pipe.model.named_modules():
            if name == "fc" or name == "norm" or name.startswith("layers."):
                module.register_forward_hook(_debug_hook(name))
