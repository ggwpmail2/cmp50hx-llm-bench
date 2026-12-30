#!/bin/bash
cd /root/dev/ninfer
N=$(ls -d bin/ninfer-linux*/ | head -1)
exec env CUDA_DEVICE_ORDER=PCI_BUS_ID $N/ninfer-serve ${MODEL:-/root/models-qwen4/Qwen4-35B-A3B-UD-Q4_K_M-ninfer-v3.ninfer} --ngram-table models/Qwen4-35B-A3B-ngram-table-IQ4_NL-ninfer-v3.ninfer --model-id qwen4-35b-a3b --host 127.0.0.1 --port 8090 --max-context ${CTX:-262144} --devices 0,1 --tensor-parallel --tensor-parallel-transport host --spec mtp --draft-tokens ${DT:-2} --lookup-ngram 8 --lookup-draft-tokens 6 --kv-dtype int8 --lm-head-q6 --structured-output --banned-script Han --banned-script Hiragana --banned-script Katakana --banned-script Hangul "$@"
