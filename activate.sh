#!/usr/bin/env bash
# 激活本项目的虚拟环境（无需 conda）
# 用法： source activate.sh
#
# 说明：本机 $HOME 不可写（沙箱限制），而 crewai 等库在 import 时会写
# ~/Library/Application Support。因此这里把 HOME 及各缓存目录统一重定向到
# 工作区内。若你需要用 git/ssh（依赖真实 ~/.gitconfig、~/.ssh），请在
# *未激活* 的终端里操作，或临时 `export HOME="$REAL_HOME"`。
_AGENT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")" && pwd)"
_AGENT_VENV="$_AGENT_DIR/.venv"

export VIRTUAL_ENV="$_AGENT_VENV"
export PATH="$_AGENT_VENV/bin:$PATH"

# 把所有会写用户目录的路径重定向到工作区内
export HOME="$_AGENT_DIR/.home"
export PIP_CACHE_DIR="$_AGENT_DIR/.pip-cache"
export HF_HOME="$_AGENT_DIR/.hf-cache"
export CREWAI_STORAGE_DIR="$_AGENT_DIR/.crewai-data"
mkdir -p "$HOME" "$PIP_CACHE_DIR" "$HF_HOME"

echo "已激活虚拟环境：$VIRTUAL_ENV"
echo "python -> $(command -v python)  ($(python --version 2>&1))"
echo "注意：HOME 已重定向到 $HOME（本机 home 不可写）"
