from llama_index.llms.ollama import Ollama
from config import TEMPERATURE


def get_llm():
    return Ollama(
        model="tinyllama",
        temperature=TEMPERATURE
    )
