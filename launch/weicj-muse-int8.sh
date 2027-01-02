#!/bin/bash
export HOME=/root
cd /root/dev/weicj-0310
export VLLM_DOCKER_COMMAND=/root/llm/docker-priv-peer VLLM_DOCKER_IMAGE=ghcr.io/weicj/vllm-2080ti-definitive:v0.3.10 CUDA_DEVICE_ORDER=PCI_BUS_ID
export SERVICE_SCOPE=local CUSTOM_ALL_REDUCE_MODE=off ENABLE_AUTO_TOOL_CHOICE=1 TOOL_CALL_PARSER=muse_glimmer NON_INTERACTIVE=1
exec ./launcher.sh --model-dir /root/models-muse-int8 --speculative-model /root/models-muse-glimmer-assistant --profile ${PROFILE:-local/muse-int8-2x20.env} --mode fast --gpu-devices 0,1 --tp-size 2 --pp-size 1 --port 8087 "$@"
