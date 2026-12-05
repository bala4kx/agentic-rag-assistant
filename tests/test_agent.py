from app.agent import Agent
from app.retriever import HybridRetriever,Chunk
def test_refuses_without_evidence():assert Agent(HybridRetriever([])).answer("Who won?")["answer"]=="I don't know"
def test_routes_to_knowledge():assert "knowledge base"in Agent(HybridRetriever([Chunk("Refunds are accepted within thirty days.","policy.txt")])).answer("refunds")["answer"]
