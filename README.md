
# PDF-Based RAG Assistant

An end-to-end Retrieval-Augmented Generation (RAG) application that allows users to ask natural-language questions about PDF documents.

The application retrieves relevant document chunks from ChromaDB and uses a Groq-powered LLM to generate context-grounded answers. It also displays the source documents used to generate each answer.

## Features

- PDF document loading using PyPDFLoader.
- Text splitting using RecursiveCharacterTextSplitter.
- Semantic embeddings using Hugging Face.
- Persistent vector storage using ChromaDB.
- Similarity-based document retrieval.
- LLM integration using Groq and LangChain.
- Context-grounded question answering.
- Source document and page-level references.
- Streamlit-based conversational interface.
- Incremental PDF ingestion using SHA-256 file hashing.
- Skips unchanged PDFs and reprocesses modified PDFs.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| LangChain | RAG orchestration |
| Hugging Face | Text embeddings |
| all-MiniLM-L6-v2 | Embedding model |
| ChromaDB | Vector database |
| Groq | LLM inference |
| Streamlit | User interface |
| PyPDF | PDF processing |

## Project Structure

```text
RAG1/
│
├── data/
│   └── pdfs/
│       └── .gitkeep
│
├── rag/
│   ├── __init__.py
│   ├── config.py
│   ├── loaders.py
│   ├── splitter.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── retrievers.py
│   ├── llm.py
│   ├── chain.py
│   └── ingest.py
│
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Prerequisites

- Python installed.
- A Groq API key.
- Git installed.
- Internet connection for downloading the embedding model and accessing Groq.

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/pdf-rag-assistant.git

cd pdf-rag-assistant
```

### 2. Create and activate a virtual environment

Windows:

```bash
python -m venv .venv

source .venv/Scripts/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root.

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-120b
```

Never commit your actual `.env` file or API key.

### 5. Add PDF documents

Place your PDF files inside:

```text
data/pdfs/
```

### 6. Run document ingestion

```bash
python -m rag.ingest
```

This process loads PDFs, splits their contents into chunks, generates embeddings, and stores them in ChromaDB.

Unchanged PDFs are skipped using SHA-256 file hashing.

### 7. Start the Streamlit application

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal, usually:

```text
http://localhost:8501
```

## How It Works

```text
       PDF Documents
             |
             v
       PDF Loader
             |
             v
       Text Splitter
             |
             v
    Hugging Face Embeddings
             |
             v
          ChromaDB
             |
             |
User Question
      |
      v
Similarity Retriever
      |
      v
Relevant Document Chunks
      |
      v
Prompt + Retrieved Context
      |
      v
       Groq LLM
      |
      v
    Final Answer
      |
      v
   Streamlit UI
```

## Current Retrieval Strategy

The application currently uses Similarity Search with ChromaDB.

The retriever fetches the top-k document chunks based on semantic similarity to the user's question.

## Security

- Store API keys in environment variables.
- Do not commit `.env` files.
- Do not upload confidential or personal PDF documents.
- Review documents before processing them with external LLM providers.

## Author

Ashutosh Upadhyay

