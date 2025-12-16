from fastapi import FastAPI
from sentence_transformers import SentenceTransformer
from typing import List
from pydantic import BaseModel

app = FastAPI()

# Load the BGE model
model = SentenceTransformer('BAAI/bge-small-zh')

class EmbedRequest(BaseModel):
    texts: List[str]

@app.post("/embed")
async def embed_texts(request: EmbedRequest) -> List[List[float]]:
    """
    Compute embeddings for a list of texts using BGE model.
    
    Args:
        request: Request containing list of input texts
        
    Returns:
        List of embedding vectors
    """
    embeddings = model.encode(request.texts)
    return embeddings.tolist()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)