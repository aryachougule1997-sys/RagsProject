import streamlit as st
from rag_backend import rag_answer

# ---- IMPORTANT ----
# We assume these already exist from your notebook:
# - vectorstore
# - rag_answer(question, top_k)
#
# If needed, you can import them from a module instead.


st.set_page_config(
    page_title="Textbook RAG Chat",
    page_icon="📘",
    layout="centered"
)

st.title("📘 Textbook Conversational RAG")
st.caption("Ask questions and get answers strictly from the textbook")

# -------------------------------
# Session State for Chat History
# -------------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# -------------------------------
# Chat Input
# -------------------------------
user_input = st.chat_input("Ask a question from the textbook...")

if user_input:
    # Show user message
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )
    with st.chat_message("user"):
        st.markdown(user_input)

    # Generate answer using RAG
    with st.chat_message("assistant"):
        with st.spinner("Searching textbook and generating answer..."):
            answer, sources = rag_answer(user_input, top_k=3)
            st.markdown(answer)

    # Save assistant response
    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )

    # Optional: show sources
    with st.expander("📄 View Source Chunks"):
        for i, doc in enumerate(sources, 1):
            st.markdown(f"**Source {i}:**")
            st.write(doc.page_content[:500])