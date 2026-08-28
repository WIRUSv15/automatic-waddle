"""
Configuration settings for Local AI application
"""

import os
from dotenv import load_dotenv

load_dotenv()

# Local LLM Configuration
LOCAL_MODEL = "mistral"  # mistral, neural-chat, llama2, orca-mini
OLLAMA_HOST = "http://localhost:11434"
MODEL_TEMPERATURE = 0.7
MAX_TOKENS = 2048

# Application Settings
APP_NAME = "Advanced Local AI Assistant"
APP_VERSION = "2.0.0"
MAX_TEXT_LENGTH = 100000
MAX_IMAGE_SIZE = 50 * 1024 * 1024  # 50MB

# Embedding Model (for vector search)
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

# UI Settings
WINDOW_WIDTH = 1200
WINDOW_HEIGHT = 800
THEME = "dark"

# Feature Flags
ENABLE_IMAGE_PROCESSING = True
ENABLE_DATA_ANALYSIS = True
ENABLE_AUTOMATION = True
ENABLE_CHAT = True
ENABLE_RAG = True  # Retrieval Augmented Generation

# Cache Settings
CACHE_EMBEDDINGS = True
VECTOR_DB_PATH = "./vector_db"

