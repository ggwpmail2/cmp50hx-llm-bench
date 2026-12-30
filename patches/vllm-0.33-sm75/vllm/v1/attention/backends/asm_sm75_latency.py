"""Qualified SM75 TP2 FP16-KV DFlash7 path. No precision or sampling changes."""
import os
import torch


def enabled(config):
    if (config is None or os.environ.get("ASM_VLLM033_SM75") != "1"
            or os.environ.get("VLLM_FLASHINFER_NATIVE_SPEC_GRAPHS") != "1"
            or config.additional_config.get("asm033_low_latency") is not True
            or config.additional_config.get("asm033_full_graph") is not True):
        return False
    from vllm.platforms import current_platform
    from vllm.config import CUDAGraphMode
    spec, parallel = config.speculative_config, config.parallel_config
    hf = config.model_config.hf_text_config
    geometries = ({"hidden_size": 5120, "num_hidden_layers": 64,
                   "num_attention_heads": 24, "num_key_value_heads": 4, "head_dim": 256},
                  {"hidden_size": 5120, "num_hidden_layers": 5,
                   "num_attention_heads": 32, "num_key_value_heads": 8, "head_dim": 128})
    comp = config.compilation_config
    return (current_platform.is_device_capability(75)
            and config.model_config.dtype == torch.float16
            and any(all(getattr(hf, k, None) == v for k, v in g.items()) for g in geometries)
            and config.cache_config.cache_dtype == "float16"
            and config.cache_config.mamba_ssm_cache_dtype == "float32"
            and config.scheduler_config.max_num_seqs == 1
            and parallel.tensor_parallel_size == 2
            and all(getattr(parallel, k, 1) == 1 for k in
                    ("decode_context_parallel_size", "prefill_context_parallel_size",
                     "pipeline_parallel_size", "data_parallel_size"))
            and spec is not None and spec.method == "dflash"
            and spec.num_speculative_tokens == 7
            and not spec.enable_adaptive_verification
            and comp.cudagraph_mode.decode_mode() == CUDAGraphMode.FULL
            and set(comp.cudagraph_capture_sizes or []) == {8}
            and comp.max_cudagraph_capture_size == 8)


def use_staged_graph_buffers(config):
    return (os.environ.get("ASM_VLLM033_SM75_EXPERIMENTAL_CUSTOM_AR") == "1"
            and enabled(config))


def disable_unqualified_custom_ar(config):
    if (config is None or os.environ.get("ASM_VLLM033_SM75") != "1"
            or config.additional_config.get("asm033_low_latency") is not True):
        return False
    from vllm.platforms import current_platform
    return (current_platform.is_device_capability(75)
            and not use_staged_graph_buffers(config))
