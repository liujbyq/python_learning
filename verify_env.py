"""逐包导入验证：确认手搓Agent 环境的关键依赖都能 import。"""
import importlib
import sys
import traceback

# (显示名, import 名)
MODS = [
    # 基础工具
    ("python-dotenv", "dotenv"), ("pydantic", "pydantic"), ("pydantic-settings", "pydantic_settings"),
    ("requests", "requests"), ("httpx", "httpx"), ("aiohttp", "aiohttp"), ("rich", "rich"),
    ("tqdm", "tqdm"), ("pyyaml", "yaml"), ("tenacity", "tenacity"), ("jinja2", "jinja2"),
    ("click", "click"), ("typer", "typer"), ("numpy", "numpy"), ("pandas", "pandas"),
    ("tiktoken", "tiktoken"),
    # LLM SDK
    ("openai", "openai"), ("anthropic", "anthropic"), ("dashscope", "dashscope"), ("zhipuai", "zhipuai"),
    # LangChain 生态
    ("langchain", "langchain"), ("langchain-core", "langchain_core"),
    ("langchain-community", "langchain_community"), ("langchain-openai", "langchain_openai"),
    ("langchain-anthropic", "langchain_anthropic"), ("langchain-text-splitters", "langchain_text_splitters"),
    ("langgraph", "langgraph"), ("langsmith", "langsmith"),
    # LlamaIndex
    ("llama-index", "llama_index"),
    # 多智能体框架
    ("crewai", "crewai"), ("autogen-agentchat", "autogen_agentchat"), ("autogen-ext", "autogen_ext"),
    ("openai-agents", "agents"), ("smolagents", "smolagents"), ("semantic-kernel", "semantic_kernel"),
    # RAG / 向量
    ("chromadb", "chromadb"), ("faiss-cpu", "faiss"), ("sentence-transformers", "sentence_transformers"),
    ("pypdf", "pypdf"),
    # 工具集成
    ("duckduckgo-search", "duckduckgo_search"), ("ddgs", "ddgs"), ("tavily-python", "tavily"),
    ("wikipedia", "wikipedia"), ("beautifulsoup4", "bs4"), ("lxml", "lxml"), ("arxiv", "arxiv"),
    # MCP
    ("mcp", "mcp"), ("langchain-mcp-adapters", "langchain_mcp_adapters"),
    # 其他
    ("pydantic-ai", "pydantic_ai"),
]

ok, fail = [], []
for name, mod in MODS:
    try:
        importlib.import_module(mod)
        ok.append(name)
    except Exception:
        fail.append((name, mod, traceback.format_exc().strip().splitlines()[-1]))

print(f"Python: {sys.version.split()[0]}  |  OK={len(ok)}  FAIL={len(fail)}")
print("-" * 60)
for name, mod, err in fail:
    print(f"[FAIL] {name} ({mod}): {err}")
if not fail:
    print("全部关键依赖导入成功 ✔")
sys.exit(1 if fail else 0)
