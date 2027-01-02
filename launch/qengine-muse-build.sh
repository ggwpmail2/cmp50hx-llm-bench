#!/bin/bash
set -e
export PATH=/usr/local/cuda/bin:$PATH LIBRARY_PATH=/usr/local/cuda/lib64:${LIBRARY_PATH:-}
cd /root/dev/qengine
CXX=g++-13 ARCHS=75 bash src/models/glimmer/build.sh
echo BUILD_DONE
