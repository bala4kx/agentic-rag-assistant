from app.retriever import HybridRetriever,Chunk
def test_bm25_returns_relevant_source():assert HybridRetriever([Chunk("Refund policy is thirty days","a.txt"),Chunk("Password reset guide","b.txt")]).search("refund policy",1)[0].source=="a.txt"
