from fastapi import FastAPI, Request
from pydantic import BaseModel
from app.cache import get_cached_response, set_cached_response
from app.ai_engine import generate_ai_response
import logging

app = FastAPI()
logging.basicConfig(level=logging.INFO)

class ChatRequest(BaseModel):
    query: str

class ChatResponse(BaseModel):
    query: str
    response: str
    cached: bool

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    query = request.query
    cached_response = get_cached_response(query)

    if cached_response:
        logging.info(f"Cache hit for query: {query}")
        return ChatResponse(query=query, response=cached_response, cached=True)

    logging.info(f"Cache miss for query: {query}")
    response = generate_ai_response(query)
    set_cached_response(query, response)
    return ChatResponse(query=query, response=response, cached=False)
