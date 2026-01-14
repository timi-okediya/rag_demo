from pathlib import Path

BASE_DIR = Path(__file__).parent
# ======================================================
# Paths
# ======================================================

DOCS_DIR = BASE_DIR / 'docs'
DATA_DIR = BASE_DIR / 'data'
VECTOR_DIR = BASE_DIR / 'vectors'

# ======================================================
# Chunking / Splitting
# (critical for small local models)
# ======================================================

CHUNK_SIZE = 256
CHUNK_OVERLAP = 40
TOP_K = 5

# ======================================================
# Embeddings
# ======================================================

# EMBED_MODEL_NAME = '/all_MiniLM-L6-v2'
EMBED_MODEL_NAME = 'nomic-embed-text'
EMBED_DIM = 384  # required for FAISS

# ======================================================
# LLM (Local)
# ======================================================

LLM_PROVIDER = "ollama"     # future-proofing
LLM_MODEL = "phi"           # or "tinyllama"
TEMPERATURE = 0.0

# ======================================================
# Behavior / Guardrails
# ======================================================

STRICT_DOCS_ONLY = True
NOT_FOUND_MESSAGE = "Not found in the documentation."


