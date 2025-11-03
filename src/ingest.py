import json
from pathlib import Path
from .embed_and_store import ingest_documents


if __name__ == '__main__':
    data_path = Path(__file__).resolve().parents[1] / 'demo_corpus' / 'sample_docs.json'
    with open(data_path, 'r', encoding='utf-8') as f:
        docs = json.load(f)
    ingest_documents(docs)
    print('Ingestion completed.')