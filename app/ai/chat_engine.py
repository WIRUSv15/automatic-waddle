"""
Chat engine with local LLM (Mistral/Neural Chat)
Completely offline - no API calls needed
"""

import requests
import json
from config import LOCAL_MODEL, OLLAMA_HOST, MODEL_TEMPERATURE, MAX_TOKENS


class ChatEngine:
    def __init__(self):
        self.conversation_history = []
        self.model = LOCAL_MODEL
        self.host = OLLAMA_HOST
        self.is_connected = self.check_connection()

    def check_connection(self) -> bool:
        """Check if Ollama is running"""
        try:
            response = requests.get(f"{self.host}/api/tags", timeout=2)
            return response.status_code == 200
        except:
            return False

    def chat(self, user_message: str) -> str:
        """
        Send message to local LLM without any restrictions.
        100% offline - no external API calls.
        """
        if not self.is_connected:
            return "❌ Error: Ollama is not running. Please start Ollama first.\n\nInstructions:\n1. Download Ollama from ollama.ai\n2. Install and run it\n3. Pull model: ollama pull mistral\n4. Try again"

        self.conversation_history.append({
            "role": "user",
            "content": user_message
        })

        try:
            # Build context from conversation
            context = "\n".join([
                f"{msg['role'].upper()}: {msg['content']}"
                for msg in self.conversation_history[-10:]  # Last 10 messages
            ])

            response = requests.post(
                f"{self.host}/api/generate",
                json={
                    "model": self.model,
                    "prompt": context,
                    "temperature": MODEL_TEMPERATURE,
                    "num_predict": MAX_TOKENS,
                    "stream": False
                },
                timeout=120
            )

            if response.status_code == 200:
                result = response.json()
                assistant_message = result.get("response", "No response").strip()
                
                self.conversation_history.append({
                    "role": "assistant",
                    "content": assistant_message
                })

                return assistant_message
            else:
                return f"Error: Model returned status {response.status_code}"

        except requests.exceptions.Timeout:
            return "⏱️ Error: Request timed out. The model might be processing a large query."
        except requests.exceptions.ConnectionError:
            return "❌ Error: Cannot connect to Ollama. Make sure it's running."
        except Exception as e:
            return f"❌ Error: {str(e)}"

    def clear_history(self):
        """Clear conversation history"""
        self.conversation_history = []

    def get_history(self):
        """Get full conversation history"""
        return self.conversation_history

    def get_available_models(self) -> list:
        """Get list of available models from Ollama"""
        try:
            response = requests.get(f"{self.host}/api/tags", timeout=5)
            if response.status_code == 200:
                data = response.json()
                models = [model["name"].split(":")[0] for model in data.get("models", [])]
                return list(set(models))
        except:
            pass
        return [self.model]

    def set_model(self, model_name: str) -> bool:
        """Switch to a different model"""
        try:
            # Test if model is available
            response = requests.post(
                f"{self.host}/api/generate",
                json={"model": model_name, "prompt": "test", "stream": False},
                timeout=10
            )
            if response.status_code == 200:
                self.model = model_name
                self.clear_history()
                return True
        except:
            pass
        return False

