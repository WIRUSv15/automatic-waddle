"""
Configuration settings for AI application
"""

import os
from dotenv import load_dotenv

load_dotenv()

# API Configuration
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY', '')
HUGGINGFACE_API_KEY = os.getenv('HUGGINGFACE_API_KEY', '')

# Application Settings
APP_NAME = "Advanced AI Assistant"
APP_VERSION = "1.0.0"
MAX_TEXT_LENGTH = 100000
MAX_IMAGE_SIZE = 50 * 1024 * 1024  # 50MB

# Model Settings
DEFAULT_MODEL = "gpt-3.5-turbo"
LOCAL_MODEL_PATH = "./models"

# UI Settings
WINDOW_WIDTH = 1200
WINDOW_HEIGHT = 800
THEME = "dark"

# Feature Flags
ENABLE_IMAGE_PROCESSING = True
ENABLE_DATA_ANALYSIS = True
ENABLE_AUTOMATION = True
ENABLE_CHAT = True
