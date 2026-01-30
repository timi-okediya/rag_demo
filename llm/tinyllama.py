from llama_index.llms.ollama import Ollama
from config import TEMPERATURE, REQUEST_TIMEOUT


def get_llm():
    return Ollama(
        model="tinyllama",
        temperature=TEMPERATURE,
        request_timeout=REQUEST_TIMEOUT
    )
