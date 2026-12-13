#!/bin/bash
# SPDX-License-Identifier: GPL-3.0-only
set -euo pipefail
cd "$(dirname "$0")/.."
[[ $(uname -sm) == "Darwin arm64" ]] || { echo 'For Apple Silicon Macs only'; exit 1; }
for cmd in node uv cc; do command -v "$cmd" >/dev/null || { echo "Missing $cmd"; exit 1; }; done
[[ -x .venv/bin/python ]] || uv venv --python 3.12
uv pip install --python .venv/bin/python python-rtmidi==1.5.8
mkdir -p build
if [[ ! -x toolchain/bin/clang ]]; then
    archive=build/pi32v2-llvm-23.1.5-2-macos-arm64.tar.xz
    curl -fL "https://github.com/jvitkauskas/pi32v2-llvm/releases/download/pi32v2-23.1.5-2/${archive##*/}" -o "$archive"
    echo "278fb43bdf11592bca55c3b49f32daebb0f962209d37786bc8c44269aa91ff79  $archive" | shasum -a 256 -c -
    mkdir -p toolchain
    tar -xf "$archive" -C toolchain --strip-components=1
fi
toolchain/bin/clang --version
