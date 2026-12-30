"""Keep native attention KV unscaled on the explicitly enabled SM75 path."""
import os


def normalize_native_kv_scales(layer):
    if os.environ.get("ASM_VLLM033_SM75") != "1":
        return False
    from vllm.platforms import current_platform
    if (not current_platform.is_device_capability(75)
            or layer.kv_cache_dtype not in ("auto", "float16", "bfloat16")):
        return False
    import torch
    with torch.no_grad():
        layer.k_scale.fill_(1.0)
        layer.v_scale.fill_(1.0)
        layer.q_scale.fill_(1.0)
    return True
