# 给你的 simpleQAAgent 加上 RAG —— 手改指南

> 这份是**思路 + 改动清单**，不是成品代码；你照着一步步敲。
> 目标：让 `src/simple_agent.py` 里的 `simpleQAAgent` 在回答前，先去你的知识库里"查资料"。

## 一、改动只有三处

| 位置 | 改什么 |
|---|---|
| `simple_agent.py` 顶部 | 增加几个 import |
| `__init__` | 多准备两样：embedding 模型 + 知识库索引 |
| `ask()` | 生成前先检索，把资料塞进 prompt |
| 新增方法 | `_retrieve(question, k)` 做检索 |

其余（`add_to_conversation_history`、`clean_conversation_history`、调 API 的部分）都不用动。

## 二、先决定：用什么算 embedding

DeepSeek **没有** embedding 接口，所以要另选一个：

- **本地模型（推荐）**：`sentence-transformers` 的 `BAAI/bge-small-zh-v1.5`，你环境里已经下好，离线免费。
- 在线 API：智谱 `embedding-3`、阿里 dashscope `text-embedding-v3` 等（需要额外 key）。

下面按**本地模型**写。

## 三、分步清单（你自己敲）

### Step 1　准备知识库
- 建一个目录，比如 `knowledge/`，放你的 `.md` / `.txt`。
- 写个读文件的小函数：遍历目录 → 得到 `[(文件名, 全文), ...]`。

### Step 2　切块
- 每篇按 `chunk_size≈300`、`overlap≈50` 切开（重叠是为了不把句子切一半）。
- 每一块都记住它来自哪个文件。
- 结果形如 `self.chunks = [{"source": 文件名, "text": 块内容}, ...]`。

### Step 3　向量化并存起来
- `self.embedder = SentenceTransformer("BAAI/bge-small-zh-v1.5")`
- `self.matrix = self.embedder.encode(texts, normalize_embeddings=True)`
- **关键**：`normalize_embeddings=True` 会把每个向量长度变成 1，于是"余弦相似度 == 点积"，检索时一个矩阵乘法就够了。
- `self.matrix` 形状是 `(N, 512)`：N 个块、每块 512 维。

### Step 4　写检索方法 `_retrieve(question, k=4)`
- 把 `question` 用**同一个模型、同样归一化**编码成向量 `q`。
- 相似度：`scores = self.matrix @ q`（一次算完所有块）。
- 取前 k：`top_idx = np.argsort(-scores)[:k]`。
- 把这些块拼成一段带来源的文字返回。

### Step 5　改 `ask()`
你原来是这样拼 messages 的：
```python
messages = [{"role": "system", "content": self.system_prompt}]
messages.extend(self.conversation_history)
```
改成——在拼 messages 之前先检索，把资料拼进 system：
```python
资料 = self._retrieve(question, k=4)          # 一段带来源的上下文
system = (self.system_prompt
          + "\n\n【参考资料】\n" + 资料
          + "\n\n请只依据参考资料回答；资料中没有就说'资料中没有相关信息'。")
messages = [{"role": "system", "content": system}]
messages.extend(self.conversation_history)
```
后面的 API 调用、把回答存入历史，保持原样。

### Step 6　自测
- 问一个**只有你知识库里才有**答案的问题 → 应引用资料回答。
- 问知识库里**没有**的 → 应回答"资料中没有相关信息"。
- 连续追问 → 多轮上下文仍然正常。

## 四、五个坑（务必注意）

1. **编码和检索必须用同一个 embedding 模型**，混用一定错。
2. **归一化**：不加 `normalize_embeddings=True`，就得用完整余弦公式（点积 ÷ 两模长之积）。
3. bge 中文模型在检索时，可在查询前加一句指令前缀（如"为这个句子生成表示以用于检索相关文章："）。v1.5 不强制，加了略好。
4. **资料只拼进"当前这一轮"**，不要写进 `self.conversation_history`——否则历史越滚越长、还会污染后续轮次。
5. 当块数上万后，把 numpy 矩阵换成 `faiss` / `chromadb` 做近似最近邻（ANN），否则暴力计算会慢。

## 五、跑通最小版之后，怎么继续进阶

按之前讲的顺序往上叠：

- **混合检索**：加 `jieba` 分词 + 手写 BM25，再用 RRF（`Σ 1/(60+rank)`）融合"向量排名"和"BM25 排名"两路。
- **重排序**：先召回 20~50 条，再用 `CrossEncoder("BAAI/bge-reranker-base")` 对"查询+块"逐条精排，取 top-3。
- **查询改写**：先让 LLM 把原问题改写成多个查询（Multi-Query），或先"编"一段假想答案再检索（HyDE）。
- **Agentic RAG**：把 `_retrieve` 做成一个工具，让模型自己决定检索几轮、换不换查询。

> `rag-from-scratch/` 里的 `stage0_chunk.py` / `stage1_naive_rag.py` 就是这个最小版的参考实现，卡住时可以对照。
