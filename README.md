# 手搓Agent —— 开发环境

一站式 Python 虚拟环境，已装齐主流 Agent 框架与依赖。

## 1. 基本信息

| 项 | 值 |
|---|---|
| 虚拟环境位置 | `./.venv/`（conda 前缀环境） |
| Python | 3.11.17 |
| 包数量 | 约 300 个 |
| 镜像源 | 清华 PyPI (`pypi.tuna.tsinghua.edu.cn`) |

## 2. 激活环境

```bash
# 方式一（推荐，不依赖 conda）
source activate.sh

# 方式二（用 conda）
source /opt/miniconda3/etc/profile.d/conda.sh
conda activate "/Users/liujianbo/手搓Agent/.venv"
```

激活后直接 `python your_agent.py`。

## 3. 验证环境

```bash
python verify_env.py     # 逐包 import，全部成功则退出码 0
```

## 4. 重新安装 / 迁移

```bash
bash install-all.sh      # 按分组顺序安装，自动生成 requirements-lock.txt
```

## 5. 已装框架一览

- **LLM SDK**：openai、anthropic、dashscope(通义)、zhipuai(智谱)
- **编排**：langchain、langchain-core、langchain-community、langchain-openai/-anthropic、langgraph、langsmith
- **RAG**：llama-index、chromadb、faiss-cpu、sentence-transformers、pypdf
- **多智能体**：crewai、crewai-tools、autogen-agentchat/-core/-ext(AutoGen 0.7.5)、openai-agents、smolagents、semantic-kernel、pydantic-ai
- **工具**：duckduckgo-search、ddgs、tavily-python、wikipedia、beautifulsoup4、lxml、arxiv
- **MCP**：mcp、langchain-mcp-adapters
- **基础**：pydantic、httpx、aiohttp、rich、tqdm、tenacity、tiktoken、numpy、pandas 等

## 6. 已知问题与约定（重要）

1. **`openai` 钉在 2.x**（`>=2.45,<3`）。crewai / llama-index / openai-agents 目前都要求 `openai<3`，装最新 3.x 会破坏它们。
2. **`protobuf` 钉在 5.29.x**：`autogen-core` 要求 `protobuf~=5.29.3`，因此把 `googleapis-common-protos` 固定为 **1.74.0**（其 1.75+ 要求 protobuf≥6.33.5，会与 AutoGen 互斥）。
3. **`zhipuai` 的 pyjwt 约束被忽略**：`zhipuai` 要求 `pyjwt<2.9`，而 `crewai` 要 `>=2.15`、`mcp` 要 `>=2.10`，无交集。这里取高版本（满足核心框架）；如只调智谱 API，建议直接用 `openai` SDK 走其 OpenAI 兼容端点，无需 `zhipuai`。
   `pip check` 会据此报一条 `zhipuai ... pyjwt` 警告，属预期，可忽略。
4. **本机 `$HOME` 不可写（沙箱限制）**：而 crewai 等库在 import 时会写 `~/Library/Application Support`，因此 `activate.sh` 会把 **`HOME` 重定向**到 `./.home/`，并把 pip / HuggingFace / crewai 等缓存也指向工作区内（`.pip-cache/`、`.hf-cache/`、`.crewai-data/`、`.conda-pkgs/`、`.home/`）。
   - **影响**：在*已激活*的 shell 里，`git` / `ssh` 会读取重定向后的 `~/.gitconfig`、`~/.ssh`。如需用它们，请在**未激活**的终端里操作，或临时 `export HOME=/Users/liujianbo`。
   - 因此请统一用 `source activate.sh` 激活本环境；直接 `source .venv/bin/activate` 不会带上这些重定向，crewai 等可能 import 失败。

## 7. 目录说明

```
.venv/               虚拟环境（勿提交）
requirements.txt     全量依赖清单（总览）
requirements/        分组依赖：core / rag / tools / multiagent / mcp
requirements-lock.txt 精确锁定的版本（300 行）
install-all.sh       一键分组安装
verify_env.py        导入自检
activate.sh          激活脚本
.env                 （可选）放 API Key，形如 OPENAI_API_KEY=...
```
