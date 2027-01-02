#!/bin/bash
cd /root/dev/qengine
M=${MODEL:-/root/models-qwen4-int6-qe}
export LD_LIBRARY_PATH=/usr/local/cuda/lib64:${LD_LIBRARY_PATH:-}
export CUDA_DEVICE_ORDER=PCI_BUS_ID QE_DEVICES=0,1 QE_P2P=0 QE_FETCH_ASSETS=0
export FLASH_DFLASH=1 FLASH_PP_CP=0 FLASH_HEAD4R=0 FLASH_DFLASH_MODEL=/root/models-qwen4-dflash2/model.safetensors
export FLASH_DFLASH_COSTS=11.98,12.94,13.66,14.44,15.12,15.75,16.41,16.84 FLASH_DFLASH_MTPCOST=11.46
export FLASH_MAX_SEQS=${SEQS:-1}
export QE_LIB=/root/dev/qengine/build_qwen4_sm75/libqflash_q35.so PYTHON=/root/dev/qengine/.venv/bin/python
exec server/run.sh ${PORT:-8096} --model $M --max-ctx ${CTX:-262144} --vision ${VISION:-0} --logit-bias-file /root/models-qwen4-int6-qe/ban-cjk.json "$@"
