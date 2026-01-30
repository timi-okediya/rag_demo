from llama_index.core.node_parser import TokenTextSplitter
from config import CHUNK_SIZE, CHUNK_OVERLAP

def get_splitter():
    """
    Token-based splitter safe for HTML-cleaned Django docs
    and Ollama embedding models.
    """
    return TokenTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
    )

def split_docs(docs):
    """
    Convert documents into chunked nodes (LlamaIndex-safe).
    """
    splitter = get_splitter()
    return splitter.get_nodes_from_documents(
        docs,
        show_progress=True
    )
