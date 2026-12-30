#!/bin/bash
cd /root/dev/weicj
mkdir -p profiles/local
cp /root/bench-engines/q4/weicj-profile-t-s5b8.env profiles/local/t-s5b8.env
export VLLM_DOCKER_COMMAND=/root/llm/docker-priv VLLM_DOCKER_IMAGE=ghcr.io/weicj/vllm-2080ti-definitive:v0.3.8 CUDA_DEVICE_ORDER=PCI_BUS_ID
export SERVICE_SCOPE=local CUSTOM_ALL_REDUCE_MODE=off ENABLE_AUTO_TOOL_CHOICE=1 TOOL_CALL_PARSER=qwen4 NON_INTERACTIVE=1
exec ./launcher.sh --model-dir /root/models-qwen4-nvfp4 --speculative-model /root/models-qwen4-dflash2 --profile ${PROFILE:-local/t-s5b8.env} --mode fast --gpu-devices 0,1 --tp-size 2 --pp-size 1 --port 8087 "$@"
