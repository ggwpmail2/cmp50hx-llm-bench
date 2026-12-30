"""Opt-in GPTQ DFlash runtime-name aliases; never quantize excluded tensors."""
import os
import re


def configure(quant_config, start_layer_id, num_hidden_layers, packed_mapping):
    if os.environ.get("ASM_VLLM033_SM75") != "1" or quant_config is None:
        return
    from vllm.platforms import current_platform
    if not current_platform.is_device_capability(75):
        return
    # get_draft_quant_config creates a fresh config, not the target config that
    # initialize_model configures. Keep unmapped checkpoint projection names:
    # GPTQ's fused-layer matcher expands qkv/gate_up itself.
    if not hasattr(quant_config, "modules_in_block_to_quantize"):
        return
    modules = quant_config.modules_in_block_to_quantize
    if not isinstance(modules, list) or any(not isinstance(x, str) for x in modules):
        raise RuntimeError("Unsupported GPTQ draft module metadata layout")
    quant_config.packed_modules_mapping = dict(packed_mapping)
    pattern = re.compile(r"(?<![A-Za-z0-9_.])layers\.(\d+)")

    def offset(match):
        index = int(match.group(1))
        return f"layers.{index + start_layer_id}" if index < num_hidden_layers else match.group(0)

    for module in tuple(modules):
        alias = pattern.sub(offset, module)
        if alias not in modules:
            modules.append(alias)

