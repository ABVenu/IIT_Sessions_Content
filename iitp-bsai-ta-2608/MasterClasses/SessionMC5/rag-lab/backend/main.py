# backend/main.py — FastAPI. Gemini key comes from the React demo screen.
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from google import genai
from google.genai import types

from rag import build_chunks, index_chunks, retrieve

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

CHAT_MODEL = "gemini-2.0-flash"
_stores = {}


class AskIn(BaseModel):
    question: str
    api_key: str = Field(min_length=8)
    k: int = 3
    temperature: float = 0


def get_store(api_key: str):
    if api_key not in _stores:
        client = genai.Client(api_key=api_key)
        chunks = build_chunks()
        if not chunks:
            raise HTTPException(status_code=500, detail="No files in docs/. Put library.md and mess.md there.")
        _stores[api_key] = index_chunks(client, chunks)
    return _stores[api_key]


@app.get("/health")
def health():
    return {"ok": True, "chunks_on_disk": len(build_chunks())}


@app.post("/ask")
def ask(body: AskIn):
    k = max(1, min(body.k, 8))
    temperature = 0 if body.temperature < 0 else min(body.temperature, 1)
    try:
        client = genai.Client(api_key=body.api_key)
        store = get_store(body.api_key)
        hits = retrieve(client, store, body.question, k=k)
    except HTTPException:
        raise
    except Exception as exc:
        raise HTTPException(status_code=400, detail=f"Gemini or retrieval failed: {exc}") from exc

    context = "\n\n".join(
        f"[{i}] ({h['source']}) {h['text']}" for i, h in enumerate(hits, start=1)
    )
    try:
        out = client.models.generate_content(
            model=CHAT_MODEL,
            contents=f"Context:\n{context}\n\nQuestion: {body.question}",
            config=types.GenerateContentConfig(
                temperature=temperature,
                system_instruction=(
                    "You are a college handbook clerk. "
                    "Use ONLY the context. If the context is silent, say you do not know. "
                    "Cite passage numbers like [1]. Do not invent fees."
                ),
            ),
        )
        answer = out.text
    except Exception as exc:
        raise HTTPException(status_code=400, detail=f"Gemini chat failed: {exc}") from exc

    return {
        "answer": answer,
        "sources": [{"id": h["id"], "source": h["source"], "text": h["text"]} for h in hits],
        "k": k,
        "temperature": temperature,
    }
