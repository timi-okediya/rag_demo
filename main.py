from rag.index import load_index
from rag.embeddings import get_embedding_model
from rag.vector_store import create_vector_store
from rag.query_engine import create_query_engine, query_docs
from rag.prompts import DOCS_ONLY_CODE_PROMPT
# from llm.tinyllama import get_llm
from llm.phi import get_llm

def main():
    print("Loading embedding model...")
    embed_model = get_embedding_model()

    print("Loading vector store...")
    vector_store = create_vector_store()

    print("Loading vector index...")
    index = load_index(
        vector_store=vector_store,
        embed_model=embed_model,
    )

    print("Loading local LLM...")
    llm = get_llm()

    print("Creating query engine...")
    query_engine = create_query_engine(
        index=index,
        llm=llm,
        system_prompt=DOCS_ONLY_CODE_PROMPT,
    )

    print("\n📚 Doc Agent ready. Type your question (exit to quit).\n")

    while True:
        query = input("Ask docs > ").strip()

        if query.lower() in {"exit", "quit"}:
            print("Goodbye.")
            break

        response = query_docs(
            query_engine=query_engine,
            query=query,
        )

        print("\n", response, "\n")


if __name__ == "__main__":
    main()
