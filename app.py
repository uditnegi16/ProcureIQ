import streamlit as st

from rag_pipeline import query_rag

st.set_page_config(page_title="ProcureIQ", page_icon="📄")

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