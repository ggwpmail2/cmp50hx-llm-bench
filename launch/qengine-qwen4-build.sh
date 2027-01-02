#!/bin/bash
set -e
export PATH=/usr/local/cuda/bin:$PATH LIBRARY_PATH=/usr/local/cuda/lib64:${LIBRARY_PATH:-}
cd /root/dev/qengine
cmake -S . -B build_qwen4_sm75 -G Ninja -DCMAKE_CUDA_COMPILER=/usr/local/cuda/bin/nvcc -DCMAKE_CXX_COMPILER=/usr/bin/g++-13 -DCMAKE_CUDA_HOST_COMPILER=/usr/bin/g++-13 -DCMAKE_CUDA_ARCHITECTURES=75 -DCMAKE_BUILD_TYPE=Release
cmake --build build_qwen4_sm75 -j 6 --target flash_run_q35 qflash_q35 cuda_compat_unit
echo BUILD_DONE
