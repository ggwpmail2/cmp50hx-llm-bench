#!/bin/bash
cd /root/dev/ninfer
N=$(ls -d bin/ninfer-linux*/ | head -1)
exec env CUDA_DEVICE_ORDER=PCI_BUS_ID $N/ninfer-serve models/Muse-Glimmer-1.5-30B-OrbitQuant-STQ-4bit-ninferall-v4.ninfer --model-id muse-glimmer --host 127.0.0.1 --port 8092 --max-context ${CTX:-262144} --device ${DEV:-1} --spec dflash2 --kv-dtype int8 --structured-output "$@"
