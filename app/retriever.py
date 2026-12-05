from dataclasses import dataclass
from rank_bm25 import BM25Okapi
from .config import settings
@dataclass
class Chunk: text:str; source:str; page:int=1
class HybridRetriever:
 def __init__(self,chunks,embedder=None,reranker=None): self.chunks,self.embedder,self.reranker=chunks,embedder,reranker; self.bm25=BM25Okapi([c.text.lower().split() for c in chunks])
 def search(self,query,k=5):
  if not self.chunks:return []
  lexical=self.bm25.get_scores(query.lower().split()); semantic=[0.0]*len(self.chunks)
  if self.embedder: semantic=self.embedder.similarity(query,[c.text for c in self.chunks])
  ids=sorted(range(len(self.chunks)),key=lambda i:.45*lexical[i]+.55*semantic[i],reverse=True)[:k*3]
  found=[self.chunks[i] for i in ids]
  return (self.reranker.rerank(query,found) if self.reranker else found)[:k]
def backend_name():
 if settings.vector_backend not in {"faiss","qdrant"}:raise ValueError("VECTOR_BACKEND must be faiss or qdrant")
 return settings.vector_backend
