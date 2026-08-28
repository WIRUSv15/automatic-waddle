"""
Configuration for Standalone AI App with Internet
Uses HuggingFace Free API + Live Web Search
"""

import os
from dotenv import load_dotenv

load_dotenv()

# ===== AI Configuration =====
# HuggingFace Free API (no key needed, public models)
AI_MODEL = "gpt2"  # Dostępne modele na HF
HUGGINGFACE_API_URL = "https://api-inference.huggingface.co/models"

# Alternatywnie - możesz wstawić swój API key do .env
HUGGINGFACE_KEY = os.getenv('HUGGINGFACE_KEY', '')  # Optional

# ===== Web Search =====
ENABLE_WEB_SEARCH = True  # Pobiera aktualne dane z internetu
SEARCH_ENGINE = "duckduckgo"  # Darmowy, bez klucza

# ===== Application Settings =====
APP_NAME = "AI Assistant Pro"
APP_VERSION = "3.0.0"
MAX_TEXT_LENGTH = 100000
MAX_IMAGE_SIZE = 50 * 1024 * 1024

# ===== UI Settings =====
WINDOW_WIDTH = 1200
WINDOW_HEIGHT = 800
THEME = "dark"

# ===== Features =====
ENABLE_IMAGE_PROCESSING = True
ENABLE_DATA_ANALYSIS = True
ENABLE_AUTOMATION = True
ENABLE_CHAT = True
ENABLE_WEB_SEARCH = True  # 🔥 Pobiera aktualne dane

# ===== Request Settings =====
REQUEST_TIMEOUT = 30  # seconds
SEARCH_RESULTS_COUNT = 5  # Liczba wyników wyszukiwania

