from pathlib import Path
from functools import lru_cache
import chromadb
from chromadb.utils.embedding_functions import SentenceTransformerEmbeddingFunction

KB_DIR = Path("kb_docs")
VECTOR_DIR = Path("vectorstore")
COLLECTION_NAME = "lab_kb"

def load_kb_docs():
    docs = []
    for p in KB_DIR.glob("*.md"):
        text = p.read_text(encoding="utf-8")
        docs.append({"id": p.stem, "text": text, "source": p.name})
    return docs

@lru_cache(maxsize=1)
def get_collection():
    VECTOR_DIR.mkdir(exist_ok=True)
    client = chromadb.PersistentClient(path=str(VECTOR_DIR))

    emb_fn = SentenceTransformerEmbeddingFunction(model_name="all-MiniLM-L6-v2")
    col = client.get_or_create_collection(
        name=COLLECTION_NAME,
        embedding_function=emb_fn
    )

    # Add docs if collection is empty
    if col.count() == 0:
        docs = load_kb_docs()
        col.add(
            ids=[d["id"] for d in docs],
            documents=[d["text"] for d in docs],
            metadatas=[{"source": d["source"]} for d in docs]
        )
    return col

def retrieve_context(query: str, k: int = 4) -> list[dict]:
    col = get_collection()
    res = col.query(query_texts=[query], n_results=k)
    out = []
    for doc, meta in zip(res["documents"][0], res["metadatas"][0]):
        out.append({"text": doc, "source": meta.get("source")})
    return out