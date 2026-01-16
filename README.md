
# 📘 Hybrid RAG PDF Question Answering System

A **Retrieval-Augmented Generation (RAG)** based application that allows users to ask questions in natural language and receive **accurate, source-grounded answers from PDF documents**.

---

## 🚀 Project Overview

This project implements a **PDF Question Answering system** using a **Hybrid RAG approach**.
Instead of generating generic answers, the system retrieves **relevant content from a PDF textbook** and uses it to generate **reliable, context-aware responses**.

The model ensures:

* Answers are **based only on document content**
* Reduced hallucinations
* Transparent source referencing

---

## ❓ What does this project do?

* Loads a PDF document
* Splits text into manageable chunks
* Retrieves the most relevant sections using hybrid retrieval
* Generates answers using a language model
* Returns both **answers and source references**

**Example:**

```text
Question: Explain SQL
Answer: Generated from textbook content with page references
```

System Architecture

The following diagram illustrates the overall workflow of the Hybrid RAG PDF Question Answering System:
flowchart TD
    A[User Question] --> B[RAG Pipeline]
    
    subgraph Document Processing
        C[PDF Document]
        D[PDF Loader<br/>(PyPDFLoader)]
        E[Text Splitter<br/>(Chunking)]
    end

    C --> D --> E

    E --> F[Retriever<br/>(Hybrid Retrieval)]
    A --> F

    F --> G[Relevant Chunks]
    G --> H[Language Model]
    H --> I[Generated Answer]

    I --> J[Answer + Source References]

---

## 🎯 Why was this project built?

This project was built to:

* Quickly extract information from large PDF documents
* Reduce manual searching through textbooks and notes
* Understand and implement **RAG systems**
* Apply **AI + NLP concepts** in a real-world use case

It also serves as a **learning and portfolio project** for AI/ML and NLP workflows.

---

## 👥 Who is this project for?

* 📚 Students querying study material
* 👨‍🏫 Teachers and researchers
* 🤖 AI/ML learners exploring RAG
* 💻 Developers building document-based chatbots

---

## 🛠 Tech Stack

* **Language:** Python
* **Framework:** LangChain
* **Document Loader:** PyPDFLoader
* **Text Splitting:** RecursiveCharacterTextSplitter
* **Environment:** Jupyter Notebook

---


---

## ⚙️ Installation & Setup

### Prerequisites

* Python 3.9+
* Jupyter Notebook

### Install Dependencies

```bash
pip install langchain langchain-community langchain-text-splitters pypdf
```

---

## ▶️ How to Run the Project

1. Clone the repository

```bash
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name
```

2. Place your PDF inside:

```text
data/textbook (2).pdf
```

3. Open the notebook

```bash
jupyter notebook icedlatte.ipynb
```

4. Run cells sequentially to:

* Load the PDF
* Split documents
* Retrieve relevant chunks
* Generate answers

---

## 🧪 Example Usage

```python
question = "Explain SQL"
answer, sources = rag_answer(question, top_k=3)
```

**Output includes:**

* AI-generated answer
* Source page references from the PDF

---

## 📈 Future Enhancements

* Add chat-based UI
* Support multiple PDFs
* Integrate vector databases (FAISS / ChromaDB)
* Deploy as a web or API service

---

## 📌 Key Learnings

* Retrieval-Augmented Generation (RAG)
* Document chunking and retrieval
* Grounded AI responses
* LangChain workflows

---

## 🧾 License

This project is intended for **educational and academic use**.
---


---

