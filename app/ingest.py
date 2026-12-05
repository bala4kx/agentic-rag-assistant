from pathlib import Path
from pypdf import PdfReader
from .retriever import Chunk
def ingest(path):
 f=Path(path);pages=[p.extract_text()or""for p in PdfReader(f).pages]if f.suffix.lower()==".pdf"else[f.read_text(encoding="utf-8",errors="ignore")]
 return[Chunk(page[i:i+800],f.name,n+1)for n,page in enumerate(pages)for i in range(0,len(page),650)if page[i:i+800].strip()]
