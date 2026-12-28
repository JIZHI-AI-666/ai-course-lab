#!/bin/bash
set -eu
cd "$(dirname "$0")"
export PATH="/opt/homebrew/bin:/usr/local/bin:/Library/Frameworks/Python.framework/Versions/3.12/bin:$PATH"
if ! command -v python3.12 >/dev/null; then
    echo "请先安装 Python 3.12，详见 README。"
    exit 1
fi
exec python3.12 启动华文智伴.py
