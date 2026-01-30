from rag.loader import load_documents
from rag.splitter import split_docs
from rag.embeddings import get_embedding_model
from rag.vector_store import create_vector_store
from rag.index import build_index


def main():
    print("Loading documents...")
    documents = load_documents()

    print("Splitting documents...")
    nodes = split_docs(documents)

    print("Loading embedding model...")
    embed_model = get_embedding_model()

    print("Creating vector store...")
    vector_store = create_vector_store()

    print("Building index...")
    build_index(
        nodes=nodes,
        embed_model=embed_model,
        vector_store=vector_store,
    )

    print("✅ Index built and persisted successfully.")


if __name__ == "__main__":
    main()
