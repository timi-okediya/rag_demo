from llama_index.core import (
    VectorStoreIndex,
    StorageContext,
    load_index_from_storage,
)

from config import INDEX_DIR


def build_index(nodes, embed_model, vector_store):
    """
    Build and persist a Chroma-backed vector index.
    """

    storage_context = StorageContext.from_defaults(
        vector_store=vector_store,
    )

    index = VectorStoreIndex(
        nodes=nodes,
        storage_context=storage_context,
        embed_model=embed_model,
    )

    # Chroma persists automatically, but this ensures metadata is saved
    storage_context.persist(persist_dir=str(INDEX_DIR))

    return index


def load_index(vector_store, embed_model):
    """
    Load an existing Chroma-backed index.
    """

    storage_context = StorageContext.from_defaults(
        vector_store=vector_store,
        persist_dir=str(INDEX_DIR),
    )

    return load_index_from_storage(
        storage_context=storage_context,
        embed_model=embed_model,
    )