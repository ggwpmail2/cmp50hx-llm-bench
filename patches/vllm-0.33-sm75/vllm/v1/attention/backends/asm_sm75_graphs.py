"""Guarded FA2 fixed-width speculative CUDA graph planning on vLLM 0.33.

Adapted from the qualified 0.21 helper (weicj d187dfd). V2 retains its own
persistent input/metadata buffers; do not transplant the old runner wrapper.
"""
import os
import torch


def query_len(config, cache_spec):
    if (os.environ.get("ASM_VLLM033_SM75") != "1"
            or config.additional_config.get("asm033_full_graph", False) is not True):
        return None
    from vllm.platforms import current_platform
    from vllm.config import CUDAGraphMode
    from vllm.v1.kv_cache_interface import AttentionSpec, iter_layer_specs
    spec, comp = config.speculative_config, config.compilation_config
    short = config.additional_config.get("asm033_short_dflash_graphs", False) is True
    proposals = getattr(spec, "num_speculative_tokens", 0)
    width = proposals + 1
    cache_dtype = config.cache_config.cache_dtype
    fp8 = (cache_dtype == "fp8"
           and config.additional_config.get("asm033_full_graph_fp8", False) is True)
    if (not current_platform.is_device_capability(75)
            or config.model_config.dtype != torch.float16
            or config.scheduler_config.max_num_seqs != 1
            or spec is None or spec.method != "dflash"
            or proposals not in ((3, 4, 7) if short else (7,))
            or (cache_dtype != "float16" and not fp8)
            or config.attention_config.use_non_causal
            or any(getattr(config.parallel_config, key, 1) != 1 for key in (
                "decode_context_parallel_size", "prefill_context_parallel_size",
                "pipeline_parallel_size", "data_parallel_size"))
            or comp.cudagraph_mode.decode_mode() != CUDAGraphMode.FULL
            or set(comp.cudagraph_capture_sizes or []) != {width}
            or comp.max_cudagraph_capture_size != width):
        return None
    found = False
    for entry in iter_layer_specs(cache_spec):
        if isinstance(entry, AttentionSpec):
            found = True
            # vLLM stores FP8 bytes as uint8; FlashInfer views them as E4M3.
            # The explicit cache_dtype gate above excludes E5M2/other uint8 modes.
            expected_dtype = torch.uint8 if fp8 else torch.float16
            allowed_heads = (256,) if fp8 else (128, 256)
            if entry.dtype != expected_dtype or entry.head_size not in allowed_heads:
                return None
    return width if found else None


def maybe_wrapper(builder, prefix_len, decodes, prefills, requests, tokens,
                  actual_tokens, max_query_len, qo_indptr, causal):
    width = query_len(builder.vllm_config, builder.kv_cache_spec)
    if (width is None or not causal or prefix_len != 0 or builder.use_dcp
            or builder.has_sinks or builder.is_kvcache_nvfp4
            or builder.disable_split_kv or builder.prefill_fixed_split_size not in (-1, None)
            or decodes != 0 or prefills != 1 or requests != 1
            or tokens != width or actual_tokens != width or max_query_len != width
            or qo_indptr.device.type != "cpu" or qo_indptr.shape != (2,)
            or qo_indptr.tolist() != [0, width]):
        return None
    from flashinfer import BatchPrefillWithPagedKVCacheWrapper
    from vllm.v1.attention.backends.utils import get_flashinfer_layout_string
    workspace = builder._get_workspace_buffer()
    key = (width, workspace.data_ptr())
    if getattr(builder, "_asm_graph_workspace", None) is not workspace:
        builder._asm_graph_workspace = workspace
        builder._asm_graph_wrappers = {}
    if key not in builder._asm_graph_wrappers:
        def ints(count):
            return torch.empty(count, dtype=torch.int32, device=builder.device)
        pages = (builder.model_config.max_model_len + builder.page_size - 1) // builder.page_size
        builder._asm_graph_wrappers[key] = BatchPrefillWithPagedKVCacheWrapper(
            workspace, get_flashinfer_layout_string(builder.kv_cache_layout), backend="fa2", use_cuda_graph=True,
            qo_indptr_buf=ints(2), paged_kv_indptr_buf=ints(2),
            paged_kv_indices_buf=ints(pages), paged_kv_last_page_len_buf=ints(1))
        print(f"ASM033_FULL_GRAPH stable FA2 plan width={width} capacity_pages={pages}", flush=True)
    return builder._asm_graph_wrappers[key]
