import time

from fastapi import FastAPI
from pydantic import BaseModel

from rag_pipeline import query_rag
import json
from pathlib import Path

app = FastAPI(title="ProcureIQ API")
LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)

LOG_FILE = LOG_DIR / "queries.log"

class QueryRequest(BaseModel):
    question: str


@app.post("/query")
def query(request: QueryRequest):
    start = time.time()

    result = query_rag(request.question)

    latency = round((time.time() - start) * 1000, 2)

    response = {
    "answer": result["answer"],
    "sources": result["sources"],
    "latency_ms": latency,
}

    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(json.dumps({
            "question": request.question,
            **response
        }) + "\n")

    return response