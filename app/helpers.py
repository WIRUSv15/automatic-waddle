"""
Helper utilities for Local AI Application
"""

import requests
import json
from typing import Dict, List, Any, Optional
from config import OLLAMA_HOST
import logging

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class OllamaClient:
    """Unified Ollama API client"""
    
    def __init__(self, host: str = OLLAMA_HOST):
        self.host = host
        self.is_connected = self.check_connection()
    
    def check_connection(self) -> bool:
        """Check if Ollama is running"""
        try:
            response = requests.get(f"{self.host}/api/tags", timeout=2)
            return response.status_code == 200
        except Exception as e:
            logger.debug(f"Connection check failed: {e}")
            return False
    
    def get_available_models(self) -> List[str]:
        """Get list of available models"""
        try:
            response = requests.get(f"{self.host}/api/tags", timeout=5)
            if response.status_code == 200:
                data = response.json()
                models = [model["name"].split(":")[0] for model in data.get("models", [])]
                return list(set(models))
        except Exception as e:
            logger.error(f"Failed to get models: {e}")
        return []
    
    def generate(self, model: str, prompt: str, **kwargs) -> str:
        """Generate response from model"""
        try:
            response = requests.post(
                f"{self.host}/api/generate",
                json={
                    "model": model,
                    "prompt": prompt,
                    "stream": False,
                    **kwargs
                },
                timeout=120
            )
            
            if response.status_code == 200:
                result = response.json()
                return result.get("response", "").strip()
            else:
                return f"Error: Status {response.status_code}"
        
        except requests.exceptions.Timeout:
            return "⏱️ Timeout: Model is taking too long"
        except requests.exceptions.ConnectionError:
            return "❌ Connection error: Ollama is not running"
        except Exception as e:
            return f"❌ Error: {str(e)}"
    
    def pull_model(self, model_name: str) -> bool:
        """Pull/download a model"""
        try:
            response = requests.post(
                f"{self.host}/api/pull",
                json={"name": model_name},
                timeout=600
            )
            return response.status_code == 200
        except:
            return False


class ContextManager:
    """Manage conversation context and history"""
    
    def __init__(self, max_history: int = 20):
        self.history: List[Dict[str, str]] = []
        self.max_history = max_history
    
    def add_message(self, role: str, content: str):
        """Add message to history"""
        self.history.append({
            "role": role,
            "content": content
        })
        
        # Keep only recent messages
        if len(self.history) > self.max_history:
            self.history = self.history[-self.max_history:]
    
    def get_context(self, num_messages: int = 10) -> str:
        """Get formatted context for model"""
        recent = self.history[-num_messages:]
        context = "\n".join([
            f"{msg['role'].upper()}: {msg['content']}"
            for msg in recent
        ])
        return context
    
    def clear(self):
        """Clear history"""
        self.history = []
    
    def export(self) -> str:
        """Export conversation as JSON"""
        return json.dumps(self.history, indent=2)


class ResponseFormatter:
    """Format and sanitize responses"""
    
    @staticmethod
    def truncate(text: str, max_length: int = 2000) -> str:
        """Truncate text to max length"""
        if len(text) > max_length:
            return text[:max_length] + f"\n\n... (truncated, total {len(text)} chars)"
        return text
    
    @staticmethod
    def clean(text: str) -> str:
        """Clean response text"""
        # Remove excessive newlines
        text = "\n".join(line for line in text.split("\n") if line.strip())
        # Remove leading/trailing whitespace
        return text.strip()
    
    @staticmethod
    def add_formatting(text: str) -> str:
        """Add HTML formatting for display"""
        # This could add markdown parsing, syntax highlighting, etc.
        return text


class ConfigValidator:
    """Validate configuration"""
    
    @staticmethod
    def is_valid_host(host: str) -> bool:
        """Check if host is valid"""
        try:
            response = requests.get(f"{host}/api/tags", timeout=2)
            return response.status_code in [200, 404]
        except:
            return False
    
    @staticmethod
    def get_system_info() -> Dict[str, Any]:
        """Get system information"""
        import platform
        import psutil
        
        return {
            "os": platform.system(),
            "python_version": platform.python_version(),
            "cpu_count": psutil.cpu_count(),
            "ram_gb": round(psutil.virtual_memory().total / (1024**3), 2),
            "available_ram_gb": round(psutil.virtual_memory().available / (1024**3), 2)
        }


# Export main classes
__all__ = [
    'OllamaClient',
    'ContextManager',
    'ResponseFormatter',
    'ConfigValidator'
]
