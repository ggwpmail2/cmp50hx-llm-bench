#!/bin/bash
cd /root/dev/qengine
export LD_LIBRARY_PATH=/usr/local/cuda/lib64:${LD_LIBRARY_PATH:-}
export CUDA_DEVICE_ORDER=PCI_BUS_ID QE_DEVICES=${QE_DEVICES:-0,1} QE_P2P=0
export QE_LIB=/root/dev/qengine/build_glimmer/libqglimmer.so
export GLIMMER_DRAFTER=${GLIMMER_DRAFTER:-/root/models-muse-glimmer-assistant}
export PYTHON=/root/dev/qengine/.venv/bin/python
exec server/run.sh ${PORT:-8095} --model /root/models-muse-glimmer --vision ${VISION:-1} "$@"
