import os
from contextlib import asynccontextmanager

from dotenv import load_dotenv
from fastapi import FastAPI, Request
from pydantic import BaseModel
from google import genai

from app.rag import RAGEngine
import time

# Load environment variables
load_dotenv()

# Gemini API Key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file")

# Gemini Client
client = genai.Client(api_key=api_key)


# FastAPI Lifespan
@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Loading RAG Engine...")
    app.state.rag = RAGEngine()
    print("RAG Engine Loaded Successfully!")
    yield


# FastAPI App
app = FastAPI(
    title="AWS Lambda RAG Bot",
    description="RAG-powered Q&A bot using AWS Lambda documentation",
    version="1.0.0",
    lifespan=lifespan
)


# Request Schema
class QuestionRequest(BaseModel):
    question: str


# Health Check Endpoint
@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


# Ask Question Endpoint
@app.post("/ask")
def ask_question(request_data: QuestionRequest, request: Request):

    rag = request.app.state.rag

    print("Starting retrieval...")

    retrieved_chunks = rag.retrieve(
        request_data.question,
        top_k=2
    )

    print("Retrieval complete")
    print(f"Retrieved chunks: {len(retrieved_chunks)}")

    # Source URLs
    sources = list(
        dict.fromkeys(
            chunk["url"]
            for chunk in retrieved_chunks
        )
    )

    # Build context
    context = "\n\n".join(
        chunk["content"]
        for chunk in retrieved_chunks
    )

    # Prompt
    prompt = f"""
You are an AWS Lambda support assistant.

Answer ONLY using the provided context.

If the answer is not available in the context, respond exactly with:

I could not find that information in the AWS Lambda documentation.

Context:
{context}

Question:
{request_data.question}
"""

    try:

        print("Calling Gemini...")

        start = time.time()

        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=prompt
        )

        print(
            f"Gemini completed in {time.time() - start:.2f} seconds"
        )

        answer = response.text

    except Exception as e:

        print(f"Gemini Error: {e}")

        answer = (
            "⚠️ Gemini API quota exceeded. "
            "Showing the most relevant AWS Lambda documentation chunk.\n\n"
            + retrieved_chunks[0]["content"][:1000]
        )

    return {
        "question": request_data.question,
        "answer": answer,
        "sources": sources
    }