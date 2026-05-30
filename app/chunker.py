import json
import os

INPUT_FILE = "data/crawled_content.json"
OUTPUT_FILE = "data/chunks.json"

CHUNK_SIZE = 500
CHUNK_OVERLAP = 50


def chunk_text(text, chunk_size=CHUNK_SIZE, overlap=CHUNK_OVERLAP):
    words = text.split()

    chunks = []

    start = 0

    while start < len(words):
        end = start + chunk_size

        chunk = " ".join(words[start:end])

        chunks.append(chunk)

        start += chunk_size - overlap

    return chunks


def create_chunks():
    with open(INPUT_FILE, "r", encoding="utf-8") as f:
        pages = json.load(f)

    all_chunks = []

    chunk_id = 1

    for page in pages:

        url = page["url"]
        content = page["content"]

        chunks = chunk_text(content)

        for chunk in chunks:

            all_chunks.append(
                {
                    "chunk_id": chunk_id,
                    "url": url,
                    "content": chunk
                }
            )

            chunk_id += 1

    os.makedirs("data", exist_ok=True)

    with open(
        OUTPUT_FILE,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            all_chunks,
            f,
            indent=2,
            ensure_ascii=False
        )

    print(f"Created {len(all_chunks)} chunks")
    print(f"Saved to {OUTPUT_FILE}")


if __name__ == "__main__":
    create_chunks()