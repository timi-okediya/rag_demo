from llama_index.llms.ollama import Ollama
from config import LLM_MODEL, TEMPERATURE


def get_llm():
    """
    Load local Phi model via Ollama.
    """
    return Ollama(
        model=LLM_MODEL,
        temperature=TEMPERATURE
    )
