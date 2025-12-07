from dotenv import load_dotenv
from fastapi import FastAPI

load_dotenv()

app = FastAPI()

import os
import qdrant_client
import google.generativeai as genai
from pydantic import BaseModel

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
QDRANT_URL = os.getenv("QDRANT_URL")
QDRANT_API_KEY = os.getenv("QDRANT_API_KEY")

genai.configure(api_key=GEMINI_API_KEY)

COLLECTION_NAME = "textbook_knowledge"

class GeminiEmbeddings:
    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        model = genai.GenerativeModel('embedding-001')
        return [model.embed_content(content=text)['embedding'] for text in texts]

class ChatRequest(BaseModel):
    query: str

@app.get("/")
async def read_root():
    return {"Hello": "World"}

@app.post("/api/chat")
async def chat_endpoint(request: ChatRequest):
    if not GEMINI_API_KEY or not QDRANT_URL or not QDRANT_API_KEY:
        return {"error": "Environment variables not set"}

    embeddings_generator = GeminiEmbeddings()
    qdrant_client_instance = qdrant_client.QdrantClient(url=QDRANT_URL, api_key=QDRANT_API_KEY)
    gemini_chat_model = genai.GenerativeModel('gemini-1.5-flash')

    # Embed the user's query
    query_embedding = embeddings_generator.embed_documents([request.query])[0]

    # Search Qdrant for relevant documents
    search_result = qdrant_client_instance.query_vectors(
        collection_name=COLLECTION_NAME,
        query_vectors=query_embedding,
        limit=3 # Retrieve top 3 relevant chunks
    )

    context_chunks = [hit.payload["page_content"] for hit in search_result]
    formatted_context = "\n\n".join(context_chunks)

    # Construct the prompt for Gemini
    prompt_messages = [
        {"role": "user", "parts": [f"Context: {formatted_context}\n\nQuestion: {request.query}"]},
    ]

    # Get response from Gemini
    chat_response = gemini_chat_model.generate_content(prompt_messages)

    return {"response": chat_response.text}