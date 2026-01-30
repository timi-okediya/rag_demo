import chromadb
from llama_index.vector_stores.chroma import ChromaVectorStore
from config import EMBED_DIM, VECTOR_DIR


def create_vector_store():
    """
    Create a ChromaDB vector store.
    """
    db = chromadb.PersistentClient(path=str(VECTOR_DIR))
    chroma_collection = db.get_or_create_collection(name="docs")
    vector_store = ChromaVectorStore(
        chroma_collection=chroma_collection,
    )
    return vector_store
