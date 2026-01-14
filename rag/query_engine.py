from rag.retriever import get_retriever
from llama_index.core import get_response_synthesizer

def create_query_engine(index, llm, prompt):
    """
    Create a query engine that performs retrieval-augmented generation.
    :param index:
    :param llm:
    :param prompt:
    :return:
    """
    query_engine = index.as_query_engine(
        llm=llm,
        similarity_top_k=None
    )

    query_engine.update_prompts(
        {"response_synthesizer:text_qa_template": prompt}
    )

    return query_engine