# core/vector_store.py
import os
from chromadb import PersistentClient
from chromadb.utils import embedding_functions

# =========================
# CONFIG
# =========================
BASE_DIR = os.path.dirname(os.path.dirname(__file__))
DB_DIR = os.path.join(BASE_DIR, "data", "chroma_db")
COLLECTION_NAME = "research_papers"

# =========================
# EMBEDDING (Gemini)
# =========================
def get_embedding_function():
    return embedding_functions.GoogleGenerativeAiEmbeddingFunction(
        model_name="models/gemini-embedding-2-preview",
        api_key=os.environ.get("GEMINI_API_KEY")
    )

# =========================
# CLIENT
# =========================
def get_chroma_client():
    return PersistentClient(path=DB_DIR)

# =========================
# COLLECTION
# =========================
def get_collection():
    client = get_chroma_client()

    return client.get_or_create_collection(
        name=COLLECTION_NAME,
        embedding_function=get_embedding_function()
    )

# =========================
# ADMIN
# =========================
def list_collections():
    client = get_chroma_client()
    return [c.name for c in client.list_collections()]

def get_collection_records(offset=0, limit=20):
    col = get_collection()
    return col.get(limit=limit, offset=offset)

def delete_record(record_id):
    col = get_collection()
    col.delete(ids=[record_id])

def count_records():
    col = get_collection()
    return col.count()

# =========================
# SEARCH (VECTOR)
# =========================
def similarity_search(query, k=5):
    col = get_collection()

    results = col.query(
        query_texts=[query],
        n_results=k
    )

    return results