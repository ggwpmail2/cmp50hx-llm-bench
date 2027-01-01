#!/bin/bash
export MAX_JOBS=20 TORCHINDUCTOR_COMPILE_THREADS=20 CUDA_DEVICE_ORDER=PCI_BUS_ID
export VISION=0 MAX_SEQS=4 GPU_UTIL=0.92 TP=2 NCCL_PROTO=LL,Simple TOOL_STRICT=auto
export MODEL=/root/models-qwen38-27b/base-oc-w4a16 PORT=8084 VLLM_API_KEY=x
export EXTRA_ARGS="--disable-custom-all-reduce"
export LIBRARY_PATH=/root/dev/hyperqwen/linkshim
cd /root/dev/hyperqwen/qwen3.8
exec bash start-turing.sh
