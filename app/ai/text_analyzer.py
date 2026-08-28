"""
Advanced text analysis module using NLP
"""

from transformers import pipeline
import nltk
from nltk.tokenize import sent_tokenize, word_tokenize
from nltk.corpus import stopwords
import pandas as pd


class TextAnalyzer:
    
    def __init__(self):
        # Download required NLTK data
        try:
            nltk.data.find('tokenizers/punkt')
        except LookupError:
            nltk.download('punkt')
        
        try:
            nltk.data.find('corpora/stopwords')
        except LookupError:
            nltk.download('stopwords')

        # Initialize transformers
        self.summarizer = pipeline("summarization", model="facebook/bart-large-cnn")
        self.sentiment_analyzer = pipeline("sentiment-analysis")
        self.zero_shot_classifier = pipeline("zero-shot-classification", model="facebook/bart-large-mnli")

    def analyze_sentiment(self, text: str) -> dict:
        """Analyze sentiment of text"""
        try:
            result = self.sentiment_analyzer(text[:512])
            return {
                'sentiment': result[0]['label'],
                'confidence': result[0]['score']
            }
        except Exception as e:
            return {'error': str(e)}

    def summarize_text(self, text: str, max_length: int = 100) -> str:
        """Summarize text"""
        try:
            if len(text.split()) < 50:
                return text
            
            summary = self.summarizer(text, max_length=max_length, min_length=30, do_sample=False)
            return summary[0]['summary_text']
        except Exception as e:
            return f"Error: {str(e)}"

    def extract_keywords(self, text: str, num_keywords: int = 10) -> list:
        """Extract keywords from text"""
        stop_words = set(stopwords.words('english'))
        words = word_tokenize(text.lower())
        keywords = [w for w in words if w.isalnum() and w not in stop_words]
        
        from collections import Counter
        freq_dist = Counter(keywords)
        return [word for word, _ in freq_dist.most_common(num_keywords)]

    def classify_text(self, text: str, categories: list) -> dict:
        """Classify text into categories"""
        try:
            result = self.zero_shot_classifier(text, categories)
            return {
                'category': result['labels'][0],
                'scores': dict(zip(result['labels'], result['scores']))
            }
        except Exception as e:
            return {'error': str(e)}

    def text_statistics(self, text: str) -> dict:
        """Calculate text statistics"""
        sentences = sent_tokenize(text)
        words = word_tokenize(text)
        
        return {
            'character_count': len(text),
            'word_count': len(words),
            'sentence_count': len(sentences),
            'avg_word_length': len(text) / len(words) if words else 0,
            'avg_sentence_length': len(words) / len(sentences) if sentences else 0
        }
