# ProcureIQ

Production-ready Retrieval-Augmented Generation (RAG) system for answering procurement questions over enterprise procurement documents.

---

## Architecture

```
Enterprise Documents
        │
        ▼
 Document Loader
        │
        ▼
 Text Splitter
        │
        ▼
 MiniLM Embeddings
        │
        ▼
 ChromaDB
        │
        ▼
 Semantic Retrieval
        │
        ▼
 CrossEncoder Reranker
        │
        ▼
 Groq Llama 3.1 8B Instant
        │
        ▼
 Answer + Source Citations
```

---

## Tech Stack

- Python
- LangChain
- HuggingFace Sentence Transformers
- ChromaDB
- CrossEncoder
- Groq
- FastAPI
- Streamlit

---

## Setup

```bash
python -m venv .venv

pip install -r requirements.txt

python generate_data.py

python ingest.py

uvicorn api:app --reload

streamlit run app.py
```

---

## Sample Query

**Question**

```
What is the bidding requirement above $50000?
```

**Response**

```
Competitive bidding is mandatory above $50000.

Sources

policy_51.txt
policy_60.txt
```

---

## Evaluation

| Metric | Result |
|---------|--------|
| Documents | 600 |
| Retrieval Coverage | 80% |
| Source Grounding | 100% |
| API Latency | ~650 ms |

---

## Project Structure

```
ProcureIQ/
├── app.py
├── api.py
├── ingest.py
├── rag_pipeline.py
├── generate_data.py
├── evaluate.py
├── data/
├── logs/
├── .github/workflows/
└── README.md
```