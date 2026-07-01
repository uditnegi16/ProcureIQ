import os

from dotenv import load_dotenv

from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_groq import ChatGroq
from sentence_transformers import CrossEncoder
from pathlib import Path

load_dotenv()

VECTOR_DB = "data/vectorstore"

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vectordb = Chroma(
    persist_directory=VECTOR_DB,
    embedding_function=embeddings,
)

reranker = CrossEncoder(
    "cross-encoder/ms-marco-MiniLM-L-6-v2"
)

llm = ChatGroq(
    model="llama-3.1-8b-instant",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0,
)


def query_rag(question: str):

    docs = vectordb.similarity_search(question, k=12)

    pairs = [[question, d.page_content] for d in docs]

    scores = reranker.predict(pairs)

    ranked = sorted(
        zip(scores, docs),
        key=lambda x: x[0],
        reverse=True,
    )

    top_docs = [doc for _, doc in ranked[:6]]

    context = "\n\n".join(doc.page_content for doc in top_docs)

    prompt = f"""
You are ProcureIQ.

Answer ONLY using the context below.

If the answer is not present, say:
"I could not find this information in the provided procurement documents."

Context:
{context}

Question:
{question}

Return:
Answer:
Sources:
"""

    response = llm.invoke(prompt)


    sources = list(
        {
            Path(d.metadata["source"]).name
            for d in top_docs
        }
    )

    return {
        "answer": response.content,
        "sources": sources,
    }