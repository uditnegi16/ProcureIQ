import streamlit as st

from rag_pipeline import query_rag
import json
from pathlib import Path
st.set_page_config(page_title="ProcureIQ", page_icon="📄")
LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)

LOG_FILE = LOG_DIR / "streamlit.log"
st.title("📄 ProcureIQ")
st.caption("Procurement Document Assistant")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

question = st.chat_input("Ask a procurement question...")

if question:
    st.session_state.messages.append(
        {"role": "user", "content": question}
    )

    with st.chat_message("user"):
        st.markdown(question)

    result = query_rag(question)
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(json.dumps({
            "question": question,
            "answer": result["answer"],
            "sources": result["sources"]
        }) + "\n")
    answer = (
        result["answer"]
        + "\n\n**Sources**\n"
        + "\n".join(f"- {s}" for s in result["sources"])
    )

    with st.chat_message("assistant"):
        st.markdown(answer)

    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )