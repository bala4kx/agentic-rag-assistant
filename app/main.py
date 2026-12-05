import json
from pathlib import Path
from fastapi import FastAPI,UploadFile,File
from fastapi.responses import StreamingResponse,FileResponse
from .retriever import HybridRetriever
from .agent import Agent
from .ingest import ingest
from .eval import evaluate
app=FastAPI(title="Agentic RAG Assistant");chunks=[];agent=Agent(HybridRetriever(chunks));Path("uploads").mkdir(exist_ok=True)
@app.get("/")
def home():return FileResponse("static/index.html")
@app.post("/upload")
async def upload(file:UploadFile=File(...)):
 path=Path("uploads")/file.filename;path.write_bytes(await file.read());chunks.extend(ingest(str(path)));agent.retriever=HybridRetriever(chunks);return {"chunks":len(chunks)}
@app.get("/chat")
def chat(q:str):
 result=agent.answer(q)
 def stream():yield f"data: {json.dumps(result)}\n\n"
 return StreamingResponse(stream(),media_type="text/event-stream")
@app.post("/evals/run")
def run_evals():return evaluate(json.loads(Path("evals/sample_questions.json").read_text()))
