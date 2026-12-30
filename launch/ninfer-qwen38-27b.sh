#!/bin/bash
cd /root/dev/ninfer
N=$(ls -d bin/ninfer-linux*/ | head -1)
exec env CUDA_DEVICE_ORDER=PCI_BUS_ID $N/ninfer-serve models/qwen3_8_27b.ninfer --model-id qwen3.8-27b --host 127.0.0.1 --port 8091 --max-context ${CTX:-262144} --devices 0,1 --tensor-parallel --tensor-parallel-transport host --spec ${SPEC:-dflash2} --draft-tokens ${DT:-7} --kv-dtype int8 --gdn-state-fp16 --structured-output "$@"
