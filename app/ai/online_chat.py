"""
AI Chat Engine with Live Web Search
Pobiera aktualne dane z internetu przed każdą odpowiedzią
"""

import requests
from duckduckgo_search import DDGS
import json
from typing import Optional, List, Dict
from config import REQUEST_TIMEOUT, SEARCH_RESULTS_COUNT


class WebSearchEngine:
    """Wyszukiwarka internetowa - DuckDuckGo (bezpłatna, bez klucza)"""
    
    def __init__(self):
        self.ddgs = DDGS()
        self.last_search_results = []
    
    def search(self, query: str, num_results: int = SEARCH_RESULTS_COUNT) -> List[Dict]:
        """
        Wyszukaj w internecie
        Zwraca najnowsze wyniki
        """
        try:
            results = self.ddgs.text(query, max_results=num_results)
            self.last_search_results = results
            
            # Format results
            formatted = []
            for result in results:
                formatted.append({
                    'title': result.get('title', ''),
                    'body': result.get('body', ''),
                    'link': result.get('link', '')
                })
            
            return formatted
        
        except Exception as e:
            return [{'error': str(e)}]
    
    def get_context(self, query: str) -> str:
        """Pobierz kontekst z wyszukiwania do prompt"""
        results = self.search(query)
        
        context = "=== AKTUALNE INFORMACJE Z INTERNETU ===\n"
        for i, result in enumerate(results, 1):
            if 'error' not in result:
                context += f"\n{i}. {result['title']}\n"
                context += f"   {result['body'][:200]}...\n"
                context += f"   Link: {result['link']}\n"
        
        return context


class AdvancedAIChat:
    """
    Zaawansowany chat AI z pobieraniem danych z internetu
    """
    
    def __init__(self):
        self.conversation_history = []
        self.search_engine = WebSearchEngine()
        self.model = "gpt2"  # HuggingFace free model
    
    def generate_response(self, prompt: str, web_search: bool = True) -> str:
        """
        Generuj odpowiedź używając:
        1. HuggingFace API (bezpłatny)
        2. Web search dla aktualnych danych
        """
        
        # 1. Wyszukaj w internecie jeśli potrzeba
        enhanced_prompt = prompt
        if web_search:
            web_context = self.search_engine.get_context(prompt)
            enhanced_prompt = f"{web_context}\n\nPytanie: {prompt}"
        
        # 2. Generuj odpowiedź
        try:
            # Opcja 1: GPT-2 (bezpłatne, bez klucza)
            response = self._generate_with_gpt2(enhanced_prompt)
            return response
        except Exception as e:
            return f"Błąd: {str(e)}"
    
    def _generate_with_gpt2(self, prompt: str, max_length: int = 512) -> str:
        """
        Generuj tekst używając GPT-2 (free model na HuggingFace)
        """
        try:
            # API Hugging Face (bez klucza)
            api_url = "https://api-inference.huggingface.co/models/gpt2"
            
            response = requests.post(
                api_url,
                json={"inputs": prompt, "parameters": {"max_length": max_length}},
                timeout=REQUEST_TIMEOUT
            )
            
            if response.status_code == 200:
                result = response.json()
                if isinstance(result, list) and len(result) > 0:
                    return result[0].get("generated_text", "Brak odpowiedzi").strip()
            
            return "Nie udało się wygenerować odpowiedzi"
        
        except Exception as e:
            return f"Błąd API: {str(e)}"
    
    def chat(self, user_message: str, use_web_search: bool = True) -> str:
        """
        Rozmowa z AI + web search
        """
        # Dodaj do historii
        self.conversation_history.append({
            "role": "user",
            "content": user_message
        })
        
        # Generuj odpowiedź
        response = self.generate_response(user_message, web_search=use_web_search)
        
        # Dodaj do historii
        self.conversation_history.append({
            "role": "assistant",
            "content": response
        })
        
        return response
    
    def clear_history(self):
        """Wyczyść historię rozmowy"""
        self.conversation_history = []
    
    def get_last_search_results(self) -> List[Dict]:
        """Zwróć ostatnie wyniki wyszukiwania"""
        return self.search_engine.last_search_results


# Singleton dla całej aplikacji
_chat_instance = None

def get_chat_engine() -> AdvancedAIChat:
    """Pobierz instancję chat engine"""
    global _chat_instance
    if _chat_instance is None:
        _chat_instance = AdvancedAIChat()
    return _chat_instance
