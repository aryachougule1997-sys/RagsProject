import subprocess
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings

# -------------------------------
# Load Embeddings & Vector Store
# -------------------------------

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vectorstore = Chroma(
    persist_directory="chroma_db",
    embedding_function=embeddings
)

# -------------------------------
# Vector Retrieval
# -------------------------------

def vector_search(query: str, top_k: int = 3):
    return vectorstore.similarity_search(query, k=top_k)

# -------------------------------
# Grounded Answer Prompt
# -------------------------------

ANSWER_PROMPT = """
You are a textbook question answering assistant.

Rules:
- Answer ONLY using the provided context
- Do NOT use outside knowledge
- Do NOT hallucinate
- If the answer is not present in the context, say:
  "Answer not found in the textbook."

Context:
{context}

Question:
{question}

Answer:
"""

# -------------------------------
# Answer Generation (Mistral)
# -------------------------------

def generate_answer(question: str, context_docs):
    context = "\n\n".join(
        f"- {doc.page_content}" for doc in context_docs
    )

    prompt = ANSWER_PROMPT.format(
        context=context,
        question=question
    )

    result = subprocess.run(
        ["ollama", "run", "mistral"],
        input=prompt,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="ignore"
    )

    return result.stdout.strip()

# -------------------------------
# MAIN RAG FUNCTION (IMPORTANT)
# -------------------------------

def rag_answer(question: str, top_k: int = 3):
    retrieved_docs = vector_search(question, top_k)
    answer = generate_answer(question, retrieved_docs)
    return answer, retrieved_docs