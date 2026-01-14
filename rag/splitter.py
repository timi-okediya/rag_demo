from llama_index.core.node_parser import SentenceSplitter
from config import CHUNK_SIZE, CHUNK_OVERLAP

def get_splitter():
    """
    Returns a sentence-based splitter configured for small local LLMs.
    """
    return SentenceSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
    )

def split_docs(docs):
    """
    Convert documents into chunked nodes.
    """
    nodes = get_splitter().get_nodes_from_documents(
        docs,
        show_progress=False
    )

    return nodes