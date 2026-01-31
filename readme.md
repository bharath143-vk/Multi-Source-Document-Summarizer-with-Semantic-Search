# Multi-Source Document Summarizer with Semantic Search

A lightweight NLP application that accepts both PDF documents and raw text as input and generates concise, context-aware summaries using semantic retrieval. The system is designed to handle unstructured data efficiently and provide grounded responses using Retrieval-Augmented Generation (RAG).

---

## 🚀 Features

- Upload and process PDF documents
- Accept raw text input alongside PDFs
- Semantic chunking and vector-based retrieval
- Context-aware summarization using RAG
- Streamlit-based interactive UI
- Works with Groq LLM

---

## 🧠 How It Works

1. User uploads a PDF and/or enters text
2. Text is extracted and split into semantic chunks
3. Embeddings are generated and stored in FAISS
4. Relevant chunks are retrieved based on user query
5. The LLM generates a grounded summary or answer

---

## 🛠️ Tech Stack

- **LangChain** – RAG pipeline and orchestration  
- **FAISS** – Vector database for semantic search  
- **Open source models** –  Llama
- **Sentence Transformers** – Embeddings  
- **Streamlit** – Frontend UI  
- **Google Colab** – Development environment  

---

