"""
config.py
---------
All the "knobs" of the project live here, so you never have to hunt
through other files to change a setting.
"""

import os
from dotenv import load_dotenv

# Loads variables from a .env file (like OPENAI_API_KEY) into the environment
load_dotenv()

# --- API ---
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# --- Paths ---
DATA_DIR = "data"                  # where you drop your PDFs
CHROMA_DIR = "chroma_db"           # where the vector database saves itself to disk

# --- Chunking ---
# We can't feed a whole PDF into the model at once, so we cut it into
# smaller overlapping pieces ("chunks"). Overlap helps avoid cutting a
# sentence in half and losing its meaning.
CHUNK_SIZE = 800        # characters per chunk
CHUNK_OVERLAP = 150     # characters shared between consecutive chunks

# --- Retrieval ---
TOP_K = 4               # how many chunks to retrieve per question

# --- Models ---
EMBEDDING_MODEL = "gemini-embedding-001"   # turns text into vectors
CHAT_MODEL = "gemini-flash-lite-latest"    # generates the final answer (lighter model, fewer capacity issues)