import faiss
from llama_index.vector_stores.faiss import FaissVectorStore
from config import EMBED_DIM

def create_vector_store():
    """
    Create a FAISS vector store.
    """

    index = faiss.IndexFlatL2(EMBED_DIM)
    return FaissVectorStore(
        faiss_index=index
    )