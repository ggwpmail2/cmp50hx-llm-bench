#!/bin/bash
export MAX_JOBS=20 TORCHINDUCTOR_COMPILE_THREADS=20 CUDA_DEVICE_ORDER=PCI_BUS_ID
export VISION=${VISION:-0} MAX_SEQS=${MAX_SEQS:-4} GPU_UTIL=${GPU_UTIL:-0.92} TP=2
export NCCL_PROTO=${NCCL_PROTO:-LL,Simple} TOOL_STRICT=${TOOL_STRICT:-auto}
export MODEL=${MODEL:-/root/models-qwen38-27b/swift15-int4} PORT=${PORT:-8084} VLLM_API_KEY=x
export EXTRA_ARGS="--disable-custom-all-reduce ${EXTRA_ARGS:-}"
export LIBRARY_PATH=/root/dev/hyperqwen/linkshim:${LIBRARY_PATH:-}
cd /root/dev/hyperqwen/qwen3.8
exec bash start-turing.sh
