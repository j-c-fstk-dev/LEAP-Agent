import os
from dotenv import load_dotenv

load_dotenv()

def getenv_int(key: str, default: int) -> int:
    try:
        return int(os.getenv(key, str(default)))
    except Exception:
        return default

def getenv_float(key: str, default: float) -> float:
    try:
        return float(os.getenv(key, str(default)))
    except Exception:
        return default

# ===== Gemini =====
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "models/gemini-1.5-flash")

# ===== RAG =====
CHROMA_DIR = os.getenv("CHROMA_DIR", "./data/chroma")
UPLOAD_DIR = os.getenv("UPLOAD_DIR", "./data/uploads")

TOP_K = getenv_int("TOP_K", 6)
CHUNK_SIZE = getenv_int("CHUNK_SIZE", 900)
CHUNK_OVERLAP = getenv_int("CHUNK_OVERLAP", 160)

# ===== Generation =====
TEMPERATURE_ANALYSIS = getenv_float("TEMPERATURE_ANALYSIS", 0.2)
TEMPERATURE_WRITING = getenv_float("TEMPERATURE_WRITING", 0.4)

MAX_DOC_CHARS = getenv_int("MAX_DOC_CHARS", 200000)
