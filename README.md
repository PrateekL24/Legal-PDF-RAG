# 📚 Legal PDF Chatbot (RAG V2)

A Production-style Retrieval-Augmented Generation (RAG) system that answers legal questions directly from PDF documents using semantic search, hybrid reranking, and LLM-based reasoning.

---

# 🚀 Features

- 📄 Chat with large legal PDF documents
- 🔍 Semantic Search using Qdrant Vector Database
- 🧠 BAAI BGE Embeddings
- ⚖️ Hybrid Retrieval Pipeline
- 🎯 CrossEncoder Reranking
- 📑 Intelligent Context Builder
- 🤖 OpenRouter LLM Integration
- 🏷 Metadata-aware Retrieval
- 📖 Query Expansion
- 🧩 Query Analysis
- 🐞 Detailed Retrieval Debug Logs

---

# 🏗 Architecture

```
                User Question
                      │
                      ▼
              Query Expansion
                      │
                      ▼
              Query Analyzer
                      │
                      ▼
           BGE Embedding Model
                      │
                      ▼
          Qdrant Dense Retrieval
             (Top 100 Chunks)
                      │
                      ▼
          Hybrid Reranker
      ├── Dense Score
      ├── CrossEncoder Score
      └── Metadata Boost
                      │
                      ▼
             Context Builder
      ├── Remove Duplicates
      ├── Merge Pages
      ├── Sort by Page
      └── Build Context
                      │
                      ▼
             OpenRouter LLM
                      │
                      ▼
                 Final Answer
```

---

# 🛠 Tech Stack

- Python
- Qdrant
- Sentence Transformers
- BAAI/bge-small-en-v1.5
- CrossEncoder (MS MARCO MiniLM)
- OpenRouter API
- Gemini / GPT Models
- PyMuPDF
- LangChain (Embeddings Only)

---

# Project Structure

```
PDF_Chatbot/
│
├── data/
├── metadata/
├── preprocessors/
├── docs/
├── evaluation/
│
├── src/
│   ├── main.py
│   ├── retriever.py
│   ├── reranker.py
│   ├── context_builder.py
│   ├── query_expander.py
│   ├── query_analyzer.py
│   ├── embedder.py
│   ├── prompts.py
│   └── settings.py
│
├── README.md
├── pyproject.toml
└── uv.lock
```

---

# Retrieval Pipeline (V2)

1. User enters a legal question.
2. Query is expanded using legal keywords.
3. Query Analyzer detects legal entities and sections.
4. Dense retrieval fetches Top 100 chunks from Qdrant.
5. Hybrid Reranker combines:
   - Dense Similarity
   - CrossEncoder Score
   - Metadata Bonus
6. Context Builder prepares the final context.
7. OpenRouter LLM generates the answer with citations.

---

# Current Capabilities

✅ Semantic Search

✅ Hybrid Reranking

✅ Metadata-aware Retrieval

✅ Intelligent Context Building

✅ Legal Question Answering

✅ Source Citations

---

# Example Questions

- What is the final judgement?
- What did the ASI conclude?
- What is Waqf?
- Who is Ram Lalla Virajman?
- What is Nirmohi Akhara?
- Compare Suit 3 and Suit 5.
- Why did the Supreme Court reject the three-way partition?
- What legal principles did the Court apply in deciding title?

---

# Future Improvements (V3)

- Hybrid Dense + BM25 Retrieval
- Better Multi-page Context Assembly
- Citation Highlighting
- Streaming Responses
- Evaluation Dashboard
- Hallucination Detection
- Multi-document Support
- FastAPI Deployment
- Docker Support

---

# Version History

## ✅ V1
- Basic PDF RAG
- Dense Retrieval
- OpenRouter Integration

## ✅ V2
- Hybrid Reranker
- Context Builder
- Metadata Boosting
- Query Expansion
- Query Analyzer
- Improved Retrieval Accuracy
- Better Source Selection

---

# Author

**Prateek Lapalikar**

Built as a hands-on project to learn and implement Production-style Retrieval-Augmented Generation (RAG) systems for legal document question answering.
