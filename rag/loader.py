from llama_index.core import SimpleDirectoryReader
from config import DOCS_DIR

def load_documents():
    """
    Load raw documentation files recursively from DOCS_DIR.
    """
    docs = SimpleDirectoryReader(
        DOCS_DIR,
        recursive=True,
    ).load_data()
    return docs