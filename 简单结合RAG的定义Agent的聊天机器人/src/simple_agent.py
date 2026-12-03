import glob
import numpy as np
from sentence_transformers import SentenceTransformer
import os
from typing import Any, Dict, List, Optional
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()  #从.env文件加载环境变量.例如API_KEY和base_url
_HERE = os.path.dirname(os.path.abspath(__file__))#当前文件所在的绝对路径，也即runoob-ai-agent/src目录
KNOWLEDGE_DIR = os.path.abspath(os.path.join(_HERE, "..", "knowledge"))#当前文件所在的上一级路径拼接上knowledge
CACHE_PATH = os.path.join(KNOWLEDGE_DIR, ".index_cache.npz")#索引缓存路径
EMBED_MODEL = "BAAI/bge-small-zh-v1.5"#嵌入模型名称

def chunk_text(text:str, chunk_size:int=300, overlap:int=50)->List[str]:
    """定长 + 重叠切块：overlap 防止句子被从中间切断。"""
    chunks = []
    start = 0
    while start < len(text):
        piece = text[start:start + chunk_size].strip()
        if piece:
            chunks.append(piece)
        start += chunk_size - overlap
    return chunks


class simpleQAAgent:
    def __init__(self, model:str="deepseek-flash", knowledge_dir:str=KNOWLEDGE_DIR, top_k:int=4):
        api_key = os.getenv("OPENAI_API_KEY")
        base_url = os.getenv("base_url")
        if not api_key:
            raise ValueError("API key not found. Please set the 'OPENAI_API_KEY' environment variable.")

        self.client = OpenAI(api_key=api_key, base_url=base_url)
        self.model = model
        self.conversation_history:List[Dict[str,str]] = []
        self.system_prompt = "你是一个有帮助的AI助手，请礼貌、准确的回答用户的问题。"

        self.embedder = SentenceTransformer("EMBED_MODEL")  # 用于向量化文本
        self.chunk_text,self.chunk_source,self.martrix=[],[],None #martrix是向量化后的知识块矩阵,index_cache.npz是存放这个东西
        self._build_index(knowledge_dir)#私有定义方法，见下文


    def _build_index(self, knowledge_dir:str,rebuild:bool=False):
        if os.path.exists(CACHE_PATH) and not rebuild:
            data = np.load(CACHE_PATH, allow_pickle=True)
            self.chunk_text = list(data["texts"])#切块后的正文内容
            self.chunk_source = list(data["sources"])#切块后的正文来源文件名
            self.martrix = data["matrix"]
            print(f"加载索引缓存：{len(self.chunk_text)}个知识块")
            return
        docs=[]
        for path in sorted(glob.glob(os.path.join(knowledge_dir,"*"))):#查找knowledge目录下的所有文件
            if path.endswith(".txt"):#只处理txt文件
                with open(path,encoding="utf-8") as f:
                    docs.append((os.path.basename(path),f.read()))#将文件名和内容作为元组添加到docs列表中

        for name,text in docs:
            for piece in chunk_text(text):
                self.chunk_text.append(piece)
                self.chunk_source.append(name)
        print(f"索引构建完成：{len(self.chunk_text)}个知识块")
        self.martrix=self.embedder.encode(self.chunk_text, normalize_embeddings=True, batch_size=64,show_progress_bar=True)
        np.savez(
                CACHE_PATH,
                texts=np.array(self.chunk_texts, dtype=object),
                sources=np.array(self.chunk_sources, dtype=object),
                matrix=self.matrix,
        )
        print(f"[索引] 完成，已缓存到 {CACHE_PATH}")
    def _retrieve(self, query:str, top_k:int=4):
        if self.martrix is None or len(self.martrix) == 0:
            print("索引矩阵为空，请先构建索引。")
            return []
        k= k or self.top_k
        q=self.embedder.encode([query],normalize_embeddings=True)[0]
        scores=self.martrix @ q
        top_indices=np.argsort(scores)[-k:][::-1]
        return [(self.chunk_text[i], self.chunk_source[i], scores[i]) for i in top_indices]


    
    def add_to_conversation_history(self, role:str, content:str):
        self.conversation_history.append({"role": role, "content": content})
        if len(self.conversation_history) > 10:
            self.conversation_history = self.conversation_history[-10:]  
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