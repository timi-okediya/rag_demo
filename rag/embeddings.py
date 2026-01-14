from llama_index.embeddings.ollama import OllamaEmbedding
from config import EMBED_MODEL_NAME

def get_embedding_model():
    """
    Returns the embedding model used for vectorization.
    """
    return  OllamaEmbedding(
        model_name=EMBED_MODEL_NAME,
    )