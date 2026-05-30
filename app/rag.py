import pickle

import faiss
from sentence_transformers import SentenceTransformer


INDEX_FILE = "data/faiss_index.bin"
METADATA_FILE = "data/chunk_metadata.pkl"

MODEL_NAME = "all-MiniLM-L6-v2"


class RAGEngine:

    def __init__(self):

        print("Loading embedding model...")
        self.model = SentenceTransformer(MODEL_NAME)

        print("Loading FAISS index...")
        self.index = faiss.read_index(INDEX_FILE)

        print("Loading metadata...")
        with open(METADATA_FILE, "rb") as f:
            self.metadata = pickle.load(f)

    def retrieve(self, question, top_k=3):

        query_embedding = self.model.encode(
            [question]
        ).astype("float32")

        distances, indices = self.index.search(
            query_embedding,
            top_k
        )

        results = []

        for idx in indices[0]:

            if idx < len(self.metadata):
                results.append(
                    self.metadata[idx]
                )

        return results


if __name__ == "__main__":

    rag = RAGEngine()

    question = "What is AWS Lambda?"

    results = rag.retrieve(question)

    print("\nQUESTION:")
    print(question)

    print("\nRETRIEVED CHUNKS:")
    print("-" * 50)

    for i, chunk in enumerate(results, start=1):

        print(f"\nResult {i}")
        print(f"URL: {chunk['url']}")
        print(chunk["content"][:500])