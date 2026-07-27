import os

# Base directory setup
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DOCUMENTS_DIR = os.path.join(BASE_DIR, "documents")
CHROMA_DB_DIR = os.path.join(BASE_DIR, "vector_store", "db")

# LLM Configuration
GEMMA_BASE_URL = "http://192.168.56.1:1234/v1"
GEMMA_MODEL_NAME = "gemma-3-27b-it" # Or whatever string the local server expects, this usually is ignored by mock servers, but we pass it.

# Embedding Configuration
EMBEDDING_MODEL_NAME = "BAAI/bge-base-en-v1.5"

# Chunking Configuration
CHUNK_SIZE_WORDS = 800
CHUNK_OVERLAP_WORDS = 150

# Retrieval Configuration
TOP_K_CHUNKS = 5
SIMILARITY_THRESHOLD = 0.6

# Ensure necessary directories exist
os.makedirs(DOCUMENTS_DIR, exist_ok=True)
os.makedirs(os.path.join(BASE_DIR, "vector_store"), exist_ok=True)
