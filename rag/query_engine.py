from config import NOT_FOUND_MESSAGE, TOP_K

from llama_index.core import PromptTemplate
from config import NOT_FOUND_MESSAGE


def create_query_engine(index, llm, system_prompt: PromptTemplate):
    query_engine = index.as_query_engine(
        llm=llm,
        similarity_top_k=TOP_K,
        response_mode="compact"
        # similarity_top_k=4,
    )

    query_engine.update_prompts(
        {
            "response_synthesizer:text_qa_template": system_prompt
        }
    )

    return query_engine

def query_docs(query_engine, query: str):
    response = query_engine.query(query)

    if not response.source_nodes:
        return NOT_FOUND_MESSAGE

    # HARD relevance filter
    relevant_nodes = [
        n for n in response.source_nodes
        if n.score is not None and n.score > 0.55
    ]

    if not relevant_nodes:
        return NOT_FOUND_MESSAGE

    response.source_nodes = relevant_nodes
    return response