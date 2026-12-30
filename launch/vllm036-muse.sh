#!/bin/bash
cd /root/dev/vllm036
source .venv/bin/activate
set -a; [ -f /root/dev/vllm036/port/env ] && . /root/dev/vllm036/port/env; set +a
export CUDA_DEVICE_ORDER=PCI_BUS_ID HF_HOME=/root/.cache/huggingface
exec vllm serve /root/models-muse-glimmer --served-model-name muse-glimmer \
  --quantization fractional_q4 --dtype half --tensor-parallel-size 2 --disable-custom-all-reduce \
  --max-model-len "${MAX_LEN:-262144}" --gpu-memory-utilization 0.92 --kv-cache-dtype int4_group32 \
  --max-num-batched-tokens 1024 --max-num-seqs 1 --long-prefill-token-threshold 128 --prefill-schedule-interval 4 \
  --limit-mm-per-prompt '{"image":64,"video":0,"audio":0}' --skip-mm-profiling \
  --speculative-config '{"method":"dflash","num_speculative_tokens":7,"model":"/root/models-muse-glimmer-assistant","attention_backend":"TRITON_ATTN","kv_cache_dtype":"float16","draft_sample_method":"greedy"}' \
  --compilation-config '{"mode":0,"cudagraph_mode":"FULL_DECODE_ONLY"}' \
  --reasoning-parser muse_glimmer --tool-call-parser muse_glimmer --enable-auto-tool-choice \
  --host 127.0.0.1 --port 8094 "$@"
