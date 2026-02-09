import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Project Root
PROJECT_ROOT = Path(__file__).parent.parent

# Data Directories (Relative to PROJECT_ROOT)
RULEBOOK_DIR = PROJECT_ROOT / "01_RULEBOOKS_PRA"
TEMPLATES_DIR = PROJECT_ROOT / "02_COREP_TEMPLATES_AND_INSTRUCTIONS"
DPM_DIR = PROJECT_ROOT / "03_DPM"
VALIDATION_DIR = PROJECT_ROOT / "04_VALIDATION_RULES"
XBRL_DIR = PROJECT_ROOT / "05_XBRL"
SAMPLE_DATA_DIR = PROJECT_ROOT / "06_SAMPLE_DATA"

# API Configuration
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Vector Store Configuration
VECTOR_STORE_PATH = PROJECT_ROOT / "faiss_index"

# LLM Configuration
LLM_MODEL = "llama-3.3-70b-versatile"
EMBEDDING_MODEL = "all-MiniLM-L6-v2"

# Application Metadata
APP_TITLE = "LLM-ASSISTED COREP REPORTING ASSISTANT"
APP_SUBTITLE = "Decision support tool for regulatory analysts"
DISCLAIMER = "Note: This is a prototype and not a production COREP engine. Decisions should be verified with official regulatory text."
