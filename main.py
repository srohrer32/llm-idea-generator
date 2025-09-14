from fastapi import FastAPI
from pydantic import BaseModel

import rag

# Create a FastAPI instance
app = FastAPI(title="LLM Idea Generation", description="Use FastAPI to generate a simple app based on Kaggle dataset",
              version="0.1.0")


# Define a Pydantic model for request/response validation
class IdeaRequest(BaseModel):
    name: str
    ticker: str = None
    price: float


# Define a path operation for the root endpoint
@app.get("/")
async def read_root():
    """
    Returns a welcome message for the API.
    """
    return {"message": "Welcome to My Simple API!"}


RAG_CHAIN = None


@app.get("/setup", status_code=201)
async def setup_rag() -> dict:
    """
    Runs setup for RAG idea generation system

    :return: bool
    """
    global RAG_CHAIN
    if RAG_CHAIN is None:
        RAG_CHAIN = rag.setup()

    return {"response": "RAG chain created successfully!"}


@app.post("/generate", status_code=200)
async def generate_prediction(idea: IdeaRequest) -> dict:
    global RAG_CHAIN
    if RAG_CHAIN is None:
        return {"error": "RAG setup failed"}

    # 5. Query the RAG System
    query = f"What is the sentiment for stock ticker {idea.ticker} for company name {idea.name}? Will it go up or down " + f"in price from the current level of {idea.price} over the next week?"
    response = RAG_CHAIN.invoke(query)

    return {"response": response}
