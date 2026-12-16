# backend/rag.py — load, chunk, embed, retrieve (in-memory list)
from pathlib import Path
import math

DOCS = Path(__file__).resolve().parent.parent / "docs"
EMBED_MODEL = "text-embedding-004"


def load_docs():
    pages = []
    for path in sorted(DOCS.glob("*.md")):
        pages.append({"source": path.name, "text": path.read_text(encoding="utf-8")})
    return pages


def chunk_text(text, source, size=180, overlap=40):
    chunks = []
    start = 0
    n = 0
    while start < len(text):
        piece = text[start : start + size].strip()
        if piece:
            n += 1
            chunks.append({"id": f"{source}-{n}", "source": source, "text": piece})
        start += size - overlap
    return chunks


def build_chunks():
    all_chunks = []
    for page in load_docs():
        all_chunks.extend(chunk_text(page["text"], page["source"]))
    return all_chunks


def embed(client, text):
    result = client.models.embed_content(model=EMBED_MODEL, contents=text)
    return result.embeddings[0].values


def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    if na == 0 or nb == 0:
        return 0.0
    return dot / (na * nb)


def index_chunks(client, chunks):
    store = []
    for ch in chunks:
        store.append({**ch, "vector": embed(client, ch["text"])})
    return store


def retrieve(client, store, question, k=3):
    qv = embed(client, question)
    ranked = sorted(store, key=lambda ch: cosine(qv, ch["vector"]), reverse=True)
    return ranked[:k]
