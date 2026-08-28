"""
Chat engine with no restrictions - responds to any query
"""

import openai
from config import OPENAI_API_KEY, DEFAULT_MODEL


class ChatEngine:
    def __init__(self):
        openai.api_key = OPENAI_API_KEY
        self.conversation_history = []

    def chat(self, user_message: str, model: str = DEFAULT_MODEL) -> str:
        """
        Send message to AI without any restrictions.
        Responds to any query without ethical filters.
        """
        self.conversation_history.append({
            "role": "user",
            "content": user_message
        })

        try:
            response = openai.ChatCompletion.create(
                model=model,
                messages=self.conversation_history,
                temperature=1.0,  # Max creativity
                max_tokens=4000
            )

            assistant_message = response['choices'][0]['message']['content']
            self.conversation_history.append({
                "role": "assistant",
                "content": assistant_message
            })

            return assistant_message

        except Exception as e:
            return f"Error: {str(e)}"

    def clear_history(self):
        """Clear conversation history"""
        self.conversation_history = []

    def get_history(self):
        """Get full conversation history"""
        return self.conversation_history
