# import os
# from pathlib import Path

# from dotenv import load_dotenv

# GROQ_MODEL = os.getenv("GROQ_MODEL")
# GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# BASE_DIR = Path(__file__).resolve().parent.parent
# PDF_DIR = BASE_DIR / "data" / "pdfs"

# CHUNK_SIZE = 500
# CHUNK_OVERLAP = 100

# CHROMA_DIR = BASE_DIR / "chroma_db"
# COLLECTION_NAME = "hr_policy_collection"

# PDF_DIR.mkdir(parents=True, exist_ok=True)
# CHROMA_DIR.mkdir(parents=True, exist_ok=True)




import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent

# Load environment variables first
load_dotenv(BASE_DIR / ".env", override=True)

# Groq configuration
GROQ_MODEL = os.getenv("GROQ_MODEL")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# PDF configuration
PDF_DIR = BASE_DIR / "data" / "pdfs"

CHUNK_SIZE = 500
CHUNK_OVERLAP = 100

# ChromaDB configuration
CHROMA_DIR = BASE_DIR / "chroma_db"
COLLECTION_NAME = "hr_policy_collection"

PDF_DIR.mkdir(parents=True, exist_ok=True)
CHROMA_DIR.mkdir(parents=True, exist_ok=True)