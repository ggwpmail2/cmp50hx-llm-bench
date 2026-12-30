"""Keep the measured PCIe IPC route local to the qualified CMP50 TP2 profile."""
import os
import torch
import torch.distributed as dist
from .asm_sm75_latency import enabled


def qualify(requested, config, group):
    # This adapter must not change upstream FlashInfer policy on other images.
    if not requested or os.environ.get("ASM_VLLM033_SM75") != "1":
        return requested
    allowed = (enabled(config)
               and os.environ.get("ASM_VLLM033_SM75_EXPERIMENTAL_CUSTOM_AR") != "1")
    if allowed:
        try:
            allowed = (torch.cuda.device_count() == 2
                       and all("CMP 50HX" in torch.cuda.get_device_name(i)
                               for i in range(2))
                       and torch.cuda.can_device_access_peer(0, 1)
                       and torch.cuda.can_device_access_peer(1, 0))
        except RuntimeError:
            allowed = False
    # Every rank enters the same workspace setup, or every rank stays on NCCL.
    # A local-only decision could strand a peer in an IPC setup collective.
    vote = torch.tensor(int(allowed), dtype=torch.int32, device="cpu")
    dist.all_reduce(vote, op=dist.ReduceOp.MIN, group=group)
    allowed = bool(vote.item())
    if not allowed:
        from vllm.logger import init_logger
        init_logger(__name__).warning_once(
            "CMP50 PCIe IPC profile is not qualified on every rank; using NCCL."
        )
    return allowed
