import json
import os
import pickle

import faiss
import numpy as np
from sentence_transformers import SentenceTransformer


CHUNKS_FILE = "data/chunks.json"
INDEX_FILE = "data/faiss_index.bin"
METADATA_FILE = "data/chunk_metadata.pkl"

MODEL_NAME = "all-MiniLM-L6-v2"


def build_embeddings():

    print("Loading chunks...")

    with open(CHUNKS_FILE, "r", encoding="utf-8") as f:
        chunks = json.load(f)

    texts = [chunk["content"] for chunk in chunks]

    print(f"Loaded {len(texts)} chunks")

    print("Loading embedding model...")

    model = SentenceTransformer(MODEL_NAME)

    print("Generating embeddings...")

    embeddings = model.encode(
        texts,
        show_progress_bar=True,
        convert_to_numpy=True
    )

    embeddings = embeddings.astype("float32")

    dimension = embeddings.shape[1]

    print(f"Embedding dimension: {dimension}")

    print("Creating FAISS index...")

    index = faiss.IndexFlatL2(dimension)

    index.add(embeddings)

    os.makedirs("data", exist_ok=True)

    print("Saving FAISS index...")

    faiss.write_index(
        index,
        INDEX_FILE
    )

    print("Saving metadata...")

    with open(METADATA_FILE, "wb") as f:
        pickle.dump(chunks, f)

    print("\nBuild completed successfully")
    print(f"Chunks      : {len(chunks)}")
    print(f"Index File  : {INDEX_FILE}")
    print(f"Metadata    : {METADATA_FILE}")


if __name__ == "__main__":
    build_embeddings()