from llama_index.core import (
    VectorStoreIndex,
    StorageContext,
    load_index_from_storage
)


def build_index(nodes, embed_model, vector_store):
    """
    Build a new vector index from nodes.
    (Version-safe implementation)
    """
    storage_context = StorageContext.from_defaults(
        vector_store=vector_store
    )

    # Create empty index first
    index = VectorStoreIndex(
        nodes=[],
        embed_model=embed_model,
        storage_context=storage_context
    )

    # Explicitly insert nodes
    index.insert_nodes(nodes)
    return index


def load_index(persist_dir, embed_model):
    """
    Load an existing vector index from disk.
    """
    storage_context = StorageContext.from_defaults(
        persist_dir=persist_dir
    )

    return load_index_from_storage(
        storage_context=storage_context,
        embed_model=embed_model
    )
