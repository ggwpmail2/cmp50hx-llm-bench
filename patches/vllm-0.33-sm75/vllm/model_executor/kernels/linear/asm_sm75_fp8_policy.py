"""Opt-in SM75 W8A16 FP8 selection, avoiding the unqualified Humming route."""
import os


def prefer_marlin(input_dtype, forced_kernel, backend):
    if (os.environ.get("ASM_VLLM033_SM75") != "1"
            or os.environ.get("ASM_VLLM033_SM75_FP8_MARLIN") != "1"
            or forced_kernel is not None or backend != "auto"):
        return False
    import torch
    from vllm.platforms import current_platform
    return input_dtype == torch.float16 and current_platform.is_device_capability(75)
