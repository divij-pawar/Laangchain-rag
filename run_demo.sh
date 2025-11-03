#!/bin/bash
# run_demo.sh

# Activate virtual environment
source .venv/bin/activate

echo "=== Cleaning old Chroma database ==="
CHROMA_DIR="./chroma_db"
if [ -d "$CHROMA_DIR" ]; then
    rm -rf "$CHROMA_DIR"
    echo "Deleted old Chroma DB at $CHROMA_DIR"
else
    echo "No existing Chroma DB found."
fi

echo "=== Running document ingestion ==="
python -m src.ingest

echo "=== Starting FastAPI server ==="
uvicorn src.main:app --reload
