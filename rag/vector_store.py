import faiss
from llama_index.vector_stores.faiss import FaissVectorStore
from config import EMBED_DIM

def create_vector_store(embed_model):
    """
    Create a FAISS vector store.
    """

    dim = len(embed_model.get_text_embedding("dim_check"))
    index = faiss.IndexFlatL2(dim)
    return FaissVectorStore(faiss_index=index)