import os
from rag.loader import load_documents
from rag.splitter import split_docs
from rag.embeddings import get_embedding_model
from rag.vector_store import create_vector_store
from rag.index import build_index

from config import VECTOR_DIR

def main ():
    print("Loading documents...")
    documents = load_documents()

    print("Splitting documents...")
    nodes = split_docs(documents)

    print("Loading embedding model...")
    embed_model = get_embedding_model()

    print("Creating vector store...")
    vector_store = create_vector_store(embed_model)

    print("Building index...")
    index = build_index(nodes, embed_model, vector_store)

    print("Persisting index...")
    os.makedirs(VECTOR_DIR, exist_ok=True)
    index.storage_context.persist(persist_dir=VECTOR_DIR)

    print("Index built and saved successfully.")


if __name__ == "__main__":
    main()