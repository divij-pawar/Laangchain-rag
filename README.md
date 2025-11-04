# langchain-rag-demo

Minimal Retrieval-Augmented Generation (RAG) demo using LangChain, Chroma, and Whoosh, with a FastAPI backend and a Streamlit frontend.

This project demonstrates a small, complete RAG pipeline. It supports ingesting documents from PDF folders or JSON files, generating embeddings, storing vectors in Chroma, indexing text in Whoosh, and serving queries via an API or Streamlit UI.


## 1. Overview

**Goal**: Build and understand a working RAG system using open-source components.

How it works:

- Load demo documents from demo_corpus/sample_docs.json.

- Generate embeddings and store them in a Chroma database.

- Create a Whoosh keyword index for text lookup.

- Expose a query API through FastAPI.

- Interact with the system through a Streamlit frontend.

### Why these components were chosen

- **LangChain**: abstraction for chaining together embedding, retrieval, and LLM calls.  
- **Chroma**: vector store for embedding persistence.  
- **Whoosh**: lightweight full-text index for metadata search.  
- **FastAPI**: backend API framework.  
- **Streamlit**: interactive frontend for demos.

## 2. Architecture overview

### High-level flow
1. Ingest raw documents from a folder of PDFs or a JSON file.
2. Chunk documents and compute embeddings.
3. Store embeddings in Chroma with metadata.
4. Index text in Whoosh for fast keyword search.
5. When queried, retrieve semantically similar chunks, rerank if needed, and generate a final answer using an LLM.

### Components
- `ingest.py` : document parsing and chunking logic.  
- `embeddings.py` : embedding computation.  
- `vector_store.py` : Chroma client.  
- `whoosh_index.py` : Whoosh index management.  
- `app/main.py` : FastAPI app.  
- `streamlit_app.py` : Streamlit frontend.


## 3. Prerequisites

- Python 3.10+  
- pip  
- Git  
## 4. Installation

```bash
git clone https://github.com/divij-pawar/langchain-rag-demo.git
cd langchain-rag-demo
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## 5. Environment variables

Create a .env file in the root directory:

```ini
OPENAI_API_KEY=your_api_key_here
CHROMA_DB_DIR=./chroma_db
WHOOSH_INDEX_DIR=./whoosh_index
LLM_MODEL=gpt-4o-mini
EMBEDDING_MODEL=text-embedding-3-small
```

## 6. Run the Demo

You can run the full demo using the provided shell script:
```bash
bash run_demo.sh --source ./demo_corpus
```
Streamlit frontend (separate)
```bash
bash run_streamlit.sh
```
- ```--source``` can point to a folder of PDFs or a single JSON file.

- If omitted, defaults to ```./demo_corpus```.

**Or, run each component manually as shown below**
### Step 1 Ingest Documents:
This loads and embeds documents from a folder or JSON file:
```bash
python -m src.ingest --source ./demo_corpus --collection my_collection
```
- ```--source```: path to folder of PDFs or JSON file

- ```--collection```: Chroma collection name
### Step 2: Start Backend (FastAPI)
```bash
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

### Step 3: Start Frontend (Streamlit)

```bash
streamlit run src/streamlit_app.py
```
Frontend UI runs at http://localhost:8501

 **Optional note**:

- You can run Streamlit in a separate terminal/session while the backend is running.  
- Make sure the backend is running before starting Streamlit, otherwise queries will fail.

## 7. Query API:

```bash
curl -X POST http://127.0.0.1:8000/api/query \
-H "Content-Type: application/json" \
-d '{"q": "What is a transformer model?"}'
```
Response Example:
```bash
{
  "answer": "Transformers are deep learning models that use self-attention to process sequences.",
  "sources": [
    {"chunk": 0, "source": "doc1", "title": "Intro to Transformers"},
    {"chunk": 0, "source": "doc2", "title": "RAG Systems"}
  ]
}
```

## 8. License

MIT License © 2025 Divij Pawar