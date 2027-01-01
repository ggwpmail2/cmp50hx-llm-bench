#!/bin/bash
cd /root/dev/ninfer
N=$(ls -d bin/ninfer-linux*/ | head -1)
exec env CUDA_DEVICE_ORDER=PCI_BUS_ID $N/ninfer-serve models/Muse-Glimmer-1.5-30B-NVFP4-ninferall-v4.ninfer --model-id muse-glimmer --host 127.0.0.1 --port 8093 --max-context 262144 --devices 0,1 --tensor-parallel --tensor-parallel-transport host --spec dflash2 --kv-dtype int8 --structured-output --prefill-cublas --prefill-chunk 4096 --draft-tokens 5 "$@"
