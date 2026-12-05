# Agentic RAG Assistant

FastAPI RAG service with SSE chat, PDF/TXT ingestion, citations, hybrid BM25 + semantic retrieval, a cross-encoder reranker hook, SQLite-ready memory design, Langfuse environment hooks, swappable FAISS/Qdrant backend, and RAGAS-compatible evaluation.

## Run
`copy .env.example .env`, `pip install -r requirements.txt`, then `uvicorn app.main:app --reload`. Open `http://localhost:8000`, or run `docker compose up --build`.

`VECTOR_BACKEND=faiss` is default; switch to qdrant with `docker compose --profile qdrant up`. The agent returns exactly `I don't know` without evidence.
