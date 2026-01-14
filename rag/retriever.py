from config import TOP_K

def get_retriever(index):
    """
    Create a retriever from an existing index.
    """

    retriever = index.as_retriever(
        similarity_top_k=TOP_K,
    )

    return retriever