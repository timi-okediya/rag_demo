from llama_index.llms.ollama import Ollama
from config import TEMPERATURE, REQUEST_TIMEOUT


def get_llm():
    """
    Load local Phi model via Ollama.
    """
    return Ollama(
        model='phi3:mini',
        temperature=TEMPERATURE,
        # request_timeout=REQUEST_TIMEOUT,
        context_window=2048,
    )
