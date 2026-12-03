"""simple_agent_rag.py —— 给你的 simpleQAAgent 加上 RAG 的参考实现。

对照 RAG_改造指南.md，重点看这四处改动：
  1. __init__       多初始化一个 embedding 模型
  2. _build_index   文档 -> 切块 -> 向量化（带磁盘缓存）
  3. _retrieve      问题 -> 余弦检索 top-k
  4. ask            把检索结果拼进 system prompt

运行：
    cd runoob-ai-agent
    source ../activate.sh
    python src/simple_agent_rag.py
"""

import glob
import os

import numpy as np
from dotenv import load_dotenv
from openai import OpenAI

# 本地 embedding 走国内镜像（一定要在 import sentence_transformers 之前设置）
os.environ.setdefault("HF_ENDPOINT", "https://hf-mirror.com")
from sentence_transformers import SentenceTransformer

load_dotenv()

_HERE = os.path.dirname(os.path.abspath(__file__))
KNOWLEDGE_DIR = os.path.abspath(os.path.join(_HERE, "..", "knowledge"))
CACHE_PATH = os.path.join(KNOWLEDGE_DIR, ".index_cache.npz")
EMBED_MODEL = "BAAI/bge-small-zh-v1.5"


def chunk_text(text, chunk_size=300, overlap=50):
    """定长 + 重叠切块：overlap 防止句子被从中间切断。"""
    chunks = []
    start = 0
    while start < len(text):
        piece = text[start:start + chunk_size].strip()
        if piece:
            chunks.append(piece)
        start += chunk_size - overlap
    return chunks


class simpleQAAgentRAG:
    def __init__(self, model="deepseek-chat", knowledge_dir=KNOWLEDGE_DIR, top_k=4):
        api_key = os.getenv("OPENAI_API_KEY")
        base_url = os.getenv("base_url")
        if not api_key:
            raise ValueError("缺少 OPENAI_API_KEY，请检查 .env")

        # —— 以下与原 simpleQAAgent 相同 ——
        self.client = OpenAI(api_key=api_key, base_url=base_url)
        self.model = model
        self.top_k = top_k
        self.conversation_history = []
        self.system_prompt = "你是一个有帮助的AI助手，请礼貌、准确地回答用户的问题。"

        # —— 新增①：RAG 需要的 embedding 模型 ——
        self.embedder = SentenceTransformer(EMBED_MODEL)
        self.chunk_texts, self.chunk_sources, self.matrix = [], [], None #martrix是向量化后的知识块矩阵,index_cache.npz是存放这个东西
        self._build_index(knowledge_dir)

    # ==================== 新增②：建索引 ====================
    def _build_index(self, knowledge_dir, rebuild=False):
        # 有缓存就直接加载，省去每次重新向量化（想重建就删掉 CACHE_PATH）
        if os.path.exists(CACHE_PATH) and not rebuild:
            data = np.load(CACHE_PATH, allow_pickle=True)
            self.chunk_texts = list(data["texts"])
            self.chunk_sources = list(data["sources"])
            self.matrix = data["matrix"]
            print(f"[索引] 从缓存加载 {len(self.chunk_texts)} 块")
            return

        docs = []
        for path in sorted(glob.glob(os.path.join(knowledge_dir, "*"))):
            if path.endswith((".txt", ".md")):
                with open(path, encoding="utf-8", errors="ignore") as f:
                    docs.append((os.path.basename(path), f.read()))

        for name, text in docs:
            for piece in chunk_text(text):
                self.chunk_texts.append(piece)
                self.chunk_sources.append(name)

        print(f"[索引] {len(docs)} 个文件 -> {len(self.chunk_texts)} 块，正在向量化（首次较慢）…")
        # 关键：normalize_embeddings=True -> 向量长度=1 -> 余弦相似度退化成点积
        self.matrix = self.embedder.encode(
            self.chunk_texts, normalize_embeddings=True,
            batch_size=64, show_progress_bar=True,
        )
        np.savez(
                    CACHE_PATH,
                    texts=np.array(self.chunk_texts, dtype=object),
                    sources=np.array(self.chunk_sources, dtype=object),
                    matrix=self.matrix,
                )
        print(f"[索引] 完成，已缓存到 {CACHE_PATH}")

    # ==================== 新增③：检索 ====================
    def _retrieve(self, question, k=None):
        if self.matrix is None or not self.chunk_texts:
            return ""
        k = k or self.top_k
        q = self.embedder.encode([question], normalize_embeddings=True)[0]
        scores = self.matrix @ q                       # 一次矩阵乘法算完所有块
        top = np.argsort(-scores)[:k]                  # 取相似度最高的 k 个
        return "\n\n".join(
            f"[来源 {self.chunk_sources[i]}]\n{self.chunk_texts[i]}" for i in top
        )

    # ==================== 原样保留 ====================
    def add_to_conversation_history(self, role, content):
        self.conversation_history.append({"role": role, "content": content})
        if len(self.conversation_history) > 10:
            self.conversation_history = self.conversation_history[-10:]

    # ==================== 改造④：ask ====================
    def ask(self, question):
        self.add_to_conversation_history("user", question)

        # RAG：先检索，把资料拼进 system（只作用于当前轮，不写进历史）
        context = self._retrieve(question)
        system = self.system_prompt
        if context:
            system += (
                "\n\n【参考资料】\n" + context
                + "\n\n请只依据参考资料回答；资料中没有就回答'资料中没有相关信息'。"
            )

        messages = [{"role": "system", "content": system}]
        messages.extend(self.conversation_history)

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=0.7,
                max_tokens=1024,
            )
            answer = response.choices[0].message.content or ""
            self.add_to_conversation_history("assistant", answer)
            return answer
        except Exception as e:
            return f"Error during API call: {e}"

    def clean_conversation_history(self):
        self.conversation_history = []


if __name__ == "__main__":
    agent = simpleQAAgentRAG()
    # 第一个问题知识库里有答案；第二个没有，用来验证"不知道就说不知道"
    for q in ["操作系统的四个特征", "今天北京天气怎么样？"]:
        print(f"\nQ: {q}")
        print(f"A: {agent.ask(q)}")
