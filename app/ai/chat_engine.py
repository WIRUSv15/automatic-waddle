"""
Chat engine with local LLM (Mistral/Neural Chat)
Completely offline - no API calls needed
Uses OllamaClient for better connection management
"""

from app.helpers import OllamaClient, ContextManager, ResponseFormatter
from config import LOCAL_MODEL


class ChatEngine:
    def __init__(self):
        self.client = OllamaClient()
        self.context = ContextManager()
        self.model = LOCAL_MODEL
        self.is_connected = self.client.is_connected
        self.available_models = self.client.get_available_models()

    def chat(self, user_message: str) -> str:
        """
        Send message to local LLM without any restrictions.
        100% offline - no external API calls.
        """
        if not self.is_connected:
            return "❌ Error: Ollama is not running. Please start Ollama first.\n\nInstructions:\n1. Download Ollama from ollama.ai\n2. Install and run it\n3. Pull model: ollama pull mistral\n4. Try again"

        self.context.add_message("user", user_message)
        
        # Get context from recent messages
        context_prompt = self.context.get_context(10)

        # Generate response
        response = self.client.generate(
            model=self.model,
            prompt=context_prompt,
            temperature=0.7,
            num_predict=2048
        )

        # Clean and add to context
        response = ResponseFormatter.clean(response)
        self.context.add_message("assistant", response)

        return response

    def clear_history(self):
        """Clear conversation history"""
        self.context.clear()

    def get_history(self):
        """Get full conversation history"""
        return self.context.history

    def get_available_models(self) -> list:
        """Get list of available models from Ollama"""
        return self.available_models

    def set_model(self, model_name: str) -> bool:
        """Switch to a different model"""
        # Test if model is available
        test_response = self.client.generate(
            model=model_name,
            prompt="test",
            num_predict=1
        )
        
        if not test_response.startswith("❌") and not test_response.startswith("⏱️"):
            self.model = model_name
            self.context.clear()
            return True
        return False

    def export_conversation(self) -> str:
        """Export conversation as JSON"""
        return self.context.export()


