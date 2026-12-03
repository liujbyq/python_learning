#!/usr/bin/env bash
# 手搓Agent —— 一键安装全部依赖（分组顺序安装，避免版本回溯爆炸）
# 用法： bash install-all.sh
set -u
cd "$(dirname "$0")"

# 环境变量：把 home / pip 缓存重定向到工作区内（本机 home 不可写）
export HOME="$PWD/.home"
export PIP_CACHE_DIR="$PWD/.pip-cache"
mkdir -p "$HOME" "$PIP_CACHE_DIR"

PY="$PWD/.venv/bin/python"
IDX="https://pypi.tuna.tsinghua.edu.cn/simple"
OPTS="--timeout 120 --upgrade-strategy only-if-needed"

if [ ! -x "$PY" ]; then
  echo "未找到虚拟环境 $PY ，请先创建环境。"; exit 1
fi

for g in core rag tools multiagent mcp; do
  echo "=================== group: $g ==================="
  if "$PY" -m pip install $OPTS -i "$IDX" -r "requirements/$g.txt"; then
    echo ">>> OK : $g"
  else
    echo ">>> FAILED : $g  （继续下一组）"
  fi
done

echo "=================== 冻结版本 ==================="
"$PY" -m pip freeze > "$PWD/requirements-lock.txt" 2>/dev/null && echo "已写入 requirements-lock.txt"
echo "=== DONE ==="
