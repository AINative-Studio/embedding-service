"""
FastAPI proxy: translates { "texts": [...] } → TEI { "inputs": [...] }
Serves on PORT (default 8000), upstream TEI on TEI_PORT (default 8090).
"""

import os
import httpx
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Union

app = FastAPI(title="ZeroDB Embedding Service", version="1.0.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

TEI_URL = f"http://localhost:{os.getenv('TEI_PORT', '8090')}"
MODEL_ID = os.getenv("MODEL_ID", "BAAI/bge-small-en-v1.5")


class EmbedRequest(BaseModel):
    texts: Union[List[str], str]
    model: str = MODEL_ID


class EmbedResponse(BaseModel):
    embeddings: List[List[float]]
    model: str
    usage: dict


@app.get("/health")
async def health():
    return {"status": "ok", "model": MODEL_ID}


@app.get("/v1/models")
async def list_models():
    return {"data": [{"id": MODEL_ID, "object": "model"}], "object": "list"}


@app.post("/v1/embeddings", response_model=EmbedResponse)
async def embed(req: EmbedRequest):
    texts = [req.texts] if isinstance(req.texts, str) else req.texts

    async with httpx.AsyncClient(timeout=30.0) as client:
        try:
            resp = await client.post(f"{TEI_URL}/embed", json={"inputs": texts})
            resp.raise_for_status()
        except httpx.HTTPError as e:
            raise HTTPException(status_code=502, detail=f"TEI upstream error: {e}")

    embeddings = resp.json()
    total_tokens = sum(len(t.split()) for t in texts)

    return EmbedResponse(
        embeddings=embeddings,
        model=req.model or MODEL_ID,
        usage={"prompt_tokens": total_tokens, "total_tokens": total_tokens},
    )
