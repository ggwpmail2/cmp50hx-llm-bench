#!/bin/bash
cd /root/dev/weicj
export VLLM_DOCKER_COMMAND=/root/llm/docker-priv VLLM_DOCKER_IMAGE=ghcr.io/weicj/vllm-2080ti-definitive:v0.3.8 CUDA_DEVICE_ORDER=PCI_BUS_ID
export SERVICE_SCOPE=local CUSTOM_ALL_REDUCE_MODE=off ENABLE_AUTO_TOOL_CHOICE=1 TOOL_CALL_PARSER=muse_glimmer NON_INTERACTIVE=1
exec ./launcher.sh --model-dir /root/models-muse-glimmer --speculative-model /root/models-muse-glimmer-assistant --profile muse15-30b/int4_w4a8/2x16G/tp2/${PROFILE:-dflash2-int4kv-1x1M-text-image.env} --mode fast --gpu-devices 0,1 --tp-size 2 --pp-size 1 --port 8087 "$@"
