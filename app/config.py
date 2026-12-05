from dataclasses import dataclass
import os
@dataclass(frozen=True)
class Settings:
    vector_backend: str = os.getenv("VECTOR_BACKEND", "faiss")
    model: str = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")
    db_path: str = "data/memory.db"
settings = Settings()
