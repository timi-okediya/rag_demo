from pathlib import Path

BASE_DIR = Path(__file__).parent
# ======================================================
# Paths
# ======================================================

DOCS_DIR = BASE_DIR / "docs"
DATA_DIR = BASE_DIR / "data"

VECTOR_DIR = DATA_DIR / "chroma"
INDEX_DIR = DATA_DIR / "index"

# ======================================================
# Chunking / Splitting
# (critical for small local models)
# ======================================================

CHUNK_SIZE = 384
CHUNK_OVERLAP = 64

TOP_K = 8

# ======================================================
# Embeddings
# ======================================================

# EMBED_MODEL_NAME = '/all_MiniLM-L6-v2'
EMBED_MODEL_NAME = 'nomic-embed-text'
# EMBED_DIM = 384  # required for FAISS
# EMBED_MODEL_NAME = "all-minilm"
EMBED_DIM = 384


# ======================================================
# LLM (Local)
# ======================================================

LLM_PROVIDER = "ollama"     # future-proofing
LLM_MODEL = "tinyllama"           # or "tinyllama"
TEMPERATURE = 0.1
REQUEST_TIMEOUT = 300
# ======================================================
# Behavior / Guardrails
# ======================================================

STRICT_DOCS_ONLY = True
NOT_FOUND_MESSAGE = "Not found in the documentation."


