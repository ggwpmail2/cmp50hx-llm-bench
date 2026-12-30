"""0.33 adapter for the previously qualified SM75 native GDN kernel."""
import glob
import importlib.util
import os
from pathlib import Path

import torch

_legacy = None
_first_prefill_seen = False
_fp16_state_enabled = False


def prepare(config=None):
    global _legacy, _fp16_state_enabled
    if _legacy is not None or os.environ.get("ASM_VLLM033_SM75_NATIVE_GDN") != "1":
        return
    if os.environ.get("ASM_VLLM033_SM75") != "1":
        raise RuntimeError("Native GDN requires the isolated 0.33 SM75 route")
    if torch.cuda.get_device_capability() != (7, 5):
        return
    _fp16_state_enabled = os.environ.get("ASM_VLLM033_SM75_EXPERIMENTAL_FP16_STATE") == "1"
    allowed_state = ("float32", "float16") if _fp16_state_enabled else ("float32",)
    if config is not None and config.cache_config.mamba_ssm_cache_dtype not in allowed_state:
        raise RuntimeError("Native SM75 GDN requires --mamba-ssm-cache-dtype float32; "
                           "attention KV dtype does not configure recurrent state")
    root = Path(__file__).with_name("asm_sm75_kernels")
    os.environ.setdefault("TORCH_EXTENSIONS_DIR", "/data/cache/torch-extensions-sm75-033-cu130-torch214")
    os.environ["TORCH_CUDA_ARCH_LIST"] = "7.5"
    os.environ.setdefault("MAX_JOBS", "2")
    # pip's cu13 headers can be a different CUDA 13 patch release than nvcc.
    # Mixing their crt/host_runtime.h breaks the compiler's __cudaLaunch ABI.
    toolkit = Path(os.environ.get("CUDA_HOME", "/usr/local/cuda")).resolve()
    if not (toolkit / "bin/nvcc").is_file() or not (toolkit / "include/cuda_runtime.h").is_file():
        raise RuntimeError("A matching CUDA toolkit compiler and headers are required")
    # cuSPARSE is installed by PyTorch's wheel, not by the base nvcc toolkit.
    # Keep vendor library headers, but never ahead of nvcc's own runtime/crt.
    vendor = glob.glob("/usr/local/lib/python*/dist-packages/nvidia/*/include")
    # CPATH is searched BEFORE explicit -isystem paths, regardless of its
    # ordering. Vendor cu13 bundles runtime headers too, so put it in the
    # system-after-command-line search path instead.
    os.environ["CPATH"] = str(toolkit / "include")
    os.environ["CPLUS_INCLUDE_PATH"] = ":".join(vendor)
    spec = importlib.util.spec_from_file_location("asm033_native_gdn", root / "legacy/sm_legacy.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module._load_ext()
    _legacy = module
    print("ASM033_GDN: native SM75 FP16 QKV / FP32 state ready", flush=True)


@torch.library.custom_op("asm033_sm75::native_gdn", mutates_args=())
def native_gdn(q: torch.Tensor, k: torch.Tensor, v: torch.Tensor,
               g: torch.Tensor, beta: torch.Tensor, state: torch.Tensor,
               cu: torch.Tensor) -> tuple[torch.Tensor, torch.Tensor]:
    global _first_prefill_seen
    if not _first_prefill_seen:
        print(f"ASM033_GDN_PREFILL_ACTIVE q={tuple(q.shape)} v={tuple(v.shape)} "
              f"state_dtype={state.dtype}", flush=True)
        _first_prefill_seen = True
    # The original kernel mutates state: preserve caller-owned KV pages.
    owned_state = state.contiguous().clone()
    return _legacy.chunk_gated_delta_rule_fwd_legacy_varlen(
        q.contiguous(), k.contiguous(), v.contiguous(), g.contiguous(),
        beta.contiguous(), cu.contiguous(), initial_state=owned_state)


@native_gdn.register_fake
def fake(q, k, v, g, beta, state, cu):
    return torch.empty_like(v), torch.empty_like(state)


def maybe_prefill(q, k, v, g, beta, initial_state, output_final_state,
                  cu_seqlens, use_qk_l2norm_in_kernel, core_attn_out):
    if (_legacy is None or use_qk_l2norm_in_kernel or initial_state is None
            or cu_seqlens is None):
        return None
    if (not q.is_cuda or q.dtype != torch.float16 or k.dtype != q.dtype
            or v.dtype != q.dtype or g.dtype != torch.float32
            or beta.dtype != torch.float32
            or (initial_state.dtype != torch.float32 and not (
                _fp16_state_enabled and initial_state.dtype == torch.float16))
            or q.ndim != 4 or q.shape[0] != 1 or q.shape[-1] != v.shape[-1]
            or q.shape[-1] not in (16, 32, 64, 128)
            or cu_seqlens.dtype != torch.int32):
        return None
    out, state = native_gdn(q, k, v, g, beta, initial_state, cu_seqlens)
    if core_attn_out is not None:
        core_attn_out.reshape(-1)[:out.numel()].copy_(out.reshape(-1))
    return out, state if output_final_state else None
