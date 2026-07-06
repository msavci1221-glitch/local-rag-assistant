# Local RAG with Microsoft Foundry Local

A Retrieval-Augmented Generation (RAG) application that runs completely locally using Microsoft Foundry Local, PostgreSQL, pgvector, and the Phi-4 Mini language model.

---

# Project Overview

This project demonstrates how to build a fully local Retrieval-Augmented Generation (RAG) system without relying on cloud-based AI services.

The application reads PDF documents, converts them into embeddings, stores them in PostgreSQL using pgvector, retrieves the most relevant document chunks based on semantic similarity, and generates grounded answers using Microsoft's Phi-4 Mini model running locally through Foundry Local.

---

# Features

- Fully local AI pipeline
- PDF document processing
- Text chunking
- Embedding generation using Sentence Transformers
- Vector database with PostgreSQL + pgvector
- Semantic similarity search
- Local LLM inference with Microsoft Foundry Local
- Streamlit web interface
- No OpenAI API required

---

# Technologies

- Python
- Microsoft Foundry Local
- Phi-4 Mini
- PostgreSQL
- pgvector
- Sentence Transformers
- OpenAI Python SDK (Local API)
- Streamlit
- PyMuPDF

---

# Project Architecture

```
                PDF
                 │
                 ▼
        PDF Reader (PyMuPDF)
                 │
                 ▼
             Chunking
                 │
                 ▼
     SentenceTransformer
                 │
                 ▼
      PostgreSQL + pgvector
                 │
                 ▼
        Semantic Search
                 │
                 ▼
          Top Relevant Chunks
                 │
                 ▼
          Prompt Construction
                 │
                 ▼
 Microsoft Foundry Local (Phi-4 Mini)
                 │
                 ▼
             Final Answer
```

---

# Project Structure

```
LocalRAG/

│
├── documents/
│   └── AGU_Bilgisayar_Staj_Yonergesi.pdf
│
├── pdf_reader.py
├── chunking.py
├── ingestion.py
├── retrieval.py
├── streamlit_app.py
│
├── requirements.txt
├── README.md
│
└── screenshots/
```

---

# Installation

Clone the repository

```bash
git clone https://github.com/USERNAME/LocalRAG.git
```

Create a virtual environment

```bash
python -m venv .venv
```

Activate the environment

Windows

```bash
.venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# Database Setup

Create PostgreSQL database

```sql
CREATE DATABASE local_rag;
```

Enable pgvector

```sql
CREATE EXTENSION vector;
```

Create documents table

```sql
CREATE TABLE documents(
    id SERIAL PRIMARY KEY,
    content TEXT,
    embedding VECTOR(384)
);
```

---

# Ingest PDF

Run

```bash
python ingestion.py
```

This will

- Read the PDF
- Split into chunks
- Generate embeddings
- Store embeddings in PostgreSQL

---

# Run Retrieval

```bash
python retrieval.py
```

Ask questions from the terminal.

---

# Run Streamlit

```bash
streamlit run streamlit_app.py
```

Then open

```
http://localhost:8501
```

---

# Example Questions

- How long is the internship?
- Who can apply for internship?
- What documents are required?
- How should the internship report be prepared?
- Who are the members of the internship commission?

---

# Test Results

| Question                       | Status                |
| ------------------------------ | --------------------- |
| Internship duration            | TRUE                  |
| Required documents             | TRUE                  |
| Internship commission          | TRUE                  |
| Internship report              | TRUE                  |
| Who can apply                  | TRUE                  |
| Questions outside the document | Returns "Bilmiyorum." |

---

# Future Improvements

- Hybrid Search
- Reranking
- Chat History
- Streaming Responses
- Multiple PDF Support
- Source Citation
- Better UI Design

---

## Home

![Home](screenshots/home.png)

## Example Answer

![Answer](screenshots/answer.png)

# Author

Computer Engineering Student
Developed by Muhammed Soner Avcı
Local Retrieval-Augmented Generation Project using Microsoft Foundry Local.
