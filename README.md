# AWS Lambda RAG Assistant

A Retrieval Augmented Generation (RAG) based Question & Answer system built using FastAPI, FAISS, Sentence Transformers, Gemini, and Streamlit.

The application crawls AWS Lambda documentation, generates embeddings, stores them in a vector database, retrieves relevant content, and answers user questions using retrieved documentation.

---

## Features

* AWS Lambda Documentation Crawling
* Text Cleaning and Processing
* Document Chunking
* Sentence Embeddings using Sentence Transformers
* Vector Search using FAISS
* Retrieval Augmented Generation (RAG)
* FastAPI REST API
* Streamlit Chat Interface
* Source Attribution for Answers

---

## Tech Stack

### Backend

* Python
* FastAPI
* FAISS
* Sentence Transformers
* Google Gemini API

### Frontend

* Streamlit

### Data Processing

* BeautifulSoup
* Requests

---

## Project Structure

```text
qa-support-bot-rag/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── crawler.py
│   ├── chunker.py
│   ├── embeddings.py
│   └── rag.py
│
├── data/
│   ├── crawled_content.json
│   ├── chunks.json
│   ├── faiss_index.bin
│   └── chunk_metadata.pkl
│
├── tests/
│   └── test_gemini.py
│
├── frontend.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

---

## RAG Workflow

1. Crawl AWS Lambda documentation
2. Extract and clean content
3. Split content into chunks
4. Generate embeddings using Sentence Transformers
5. Store embeddings in FAISS vector database
6. Retrieve top matching chunks for user queries
7. Generate answers using retrieved context
8. Display answers with source references

---

## Setup Instructions

### 1. Clone Repository

```bash
git clone <repository-url>
cd qa-support-bot-rag
```

### 2. Create Virtual Environment

```bash
python -m venv .venv
```

Activate:

#### Windows

```bash
.venv\Scripts\activate
```

#### Linux / Mac

```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file:

```env
GEMINI_API_KEY=your_api_key_here
```

### 5. Crawl Documentation

```bash
python app/crawler.py
```

### 6. Create Chunks

```bash
python app/chunker.py
```

### 7. Generate Embeddings and Build FAISS Index

```bash
python app/embeddings.py
```

### 8. Run FastAPI Backend

```bash
uvicorn app.main:app --reload
```

Backend URL:

```text
http://127.0.0.1:8000
```

Swagger Documentation:

```text
http://127.0.0.1:8000/docs
```

### 9. Run Streamlit Frontend

```bash
streamlit run frontend.py
```

Frontend URL:

```text
http://localhost:8501
```

---

## API Endpoints

### Health Check

```http
GET /health
```

Response:

```json
{
  "status": "healthy"
}
```

### Ask Question

```http
POST /ask
```

Request:

```json
{
  "question": "What is AWS Lambda?"
}
```

Response:

```json
{
  "question": "What is AWS Lambda?",
  "answer": "...",
  "sources": [
    "https://docs.aws.amazon.com/lambda/latest/dg/"
  ]
}
```

---

## Sample Questions

* What is AWS Lambda?
* What is a Lambda Layer?
* What programming languages are supported by Lambda?
* What are Lambda Extensions?
* How does Lambda integrate with AWS IoT?

---

## Future Improvements

* Hybrid Search (BM25 + Vector Search)
* Conversation Memory
* Multi-Website Crawling
* Docker Support
* Deployment on AWS/GCP/Azure
* Authentication and User Sessions

---

## Author

**Anwar Shaik**