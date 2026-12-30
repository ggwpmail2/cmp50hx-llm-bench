#!/bin/bash
cd /root/dev/weicj
export VLLM_DOCKER_COMMAND=/root/llm/docker-priv VLLM_DOCKER_IMAGE=ghcr.io/weicj/vllm-2080ti-definitive:v0.3.8 CUDA_DEVICE_ORDER=PCI_BUS_ID
export SERVICE_SCOPE=local CUSTOM_ALL_REDUCE_MODE=off ENABLE_AUTO_TOOL_CHOICE=1 TOOL_CALL_PARSER=${TCP:-qwen3_xml} NON_INTERACTIVE=1
exec ./launcher.sh --model-dir /root/models-qwen38-27b/swift15-int4 --profile ${PROFILE:-qwen38-27b/int4_w4a16/2x16G/tp2/mtp3-fp8kv-1x262K-text-only.env} --mode fast --gpu-devices 0,1 --tp-size 2 --pp-size 1 --port 8087 "$@"
