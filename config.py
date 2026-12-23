import os

APP_DIR = os.path.dirname(os.path.abspath(__file__))
INDEX_PATH = os.path.join(APP_DIR, "vector_store", "index.faiss")
CHUNKS_PATH = os.path.join(APP_DIR, "vector_store", "chunks.json")

EMBEDDING_MODEL = "all-MiniLM-L6-v2"   # must match the model used in Colab
GROQ_MODEL = "openai/gpt-oss-120b"

TOP_K = 4          # number of chunks to retrieve
MIN_SCORE = 0.25   # lower if too many "not found", raise if off-topic answers

NOT_FOUND = "I couldn't find this in ShopEasy's documents"
