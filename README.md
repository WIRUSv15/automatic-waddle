# Advanced AI Desktop Application

Zaawansowany program AI z interfejsem graficznym (GUI). Zawiera pełny zestaw narzędzi AI bez ograniczeń bezpieczeństwa.

## Funkcjonalności

✅ **Chat AI** - Rozmowy z AI bez filtrów bezpieczeństwa  
✅ **Przetwarzanie obrazów** - Detekcja twarzy, filtry, transformacje  
✅ **Analiza tekstu** - Sentyment, streszczanie, słowa kluczowe  
✅ **Analiza danych** - Statystyki, korelacje, anomalie  
✅ **Automatyzacja zadań** - Wykonywanie poleceń, skrypty wsadowe  

## Wymagania

- Python 3.9+
- OpenAI API Key (dla chat)
- 8GB RAM minimum
- Windows/Linux/macOS

## Instalacja

1. **Zainstaluj Python**: https://www.python.org (zaznacz "Add Python to PATH")

2. **Zainstaluj zależności**:
```bash
pip install -r requirements.txt
```

3. **Konfiguracja** (opcjonalnie):
Utwórz plik `.env`:
```
OPENAI_API_KEY=your_api_key_here
HUGGINGFACE_API_KEY=your_api_key_here
```

## Uruchomienie

```bash
python main.py
```

## Struktura projektu

```
.
├── main.py                 # Punkt wejścia
├── config.py              # Konfiguracja
├── requirements.txt       # Zależności
├── app/
│   ├── ai/               # Moduły AI
│   │   ├── chat_engine.py
│   │   ├── image_processor.py
│   │   ├── text_analyzer.py
│   │   ├── data_analyzer.py
│   │   └── automation.py
│   └── gui/              # Interfejs użytkownika
│       ├── main_window.py
│       └── tabs/
│           ├── chat_tab.py
│           ├── image_tab.py
│           ├── text_tab.py
│           ├── data_tab.py
│           └── automation_tab.py
```

## Funkcje AI

### Chat (bez filtrów)
- Rozmowy z modelami GPT
- Historia konwersacji
- Brak ograniczeń bezpieczeństwa

### Przetwarzanie Obrazów
- Detekcja twarzy
- Filtracja obrazów
- Transformacje geometryczne
- Detekcja krawędzi

### Analiza Tekstu
- Analiza sentymentu
- Streszczanie tekstu
- Ekstrakcja słów kluczowych
- Statystyki tekstu

### Analiza Danych
- Statystyki opisowe
- Korelacje
- Detekcja anomalii
- Predykcje

### Automatyzacja
- Wykonywanie poleceń systemowych
- Tworzenie skryptów wsadowych
- Monitorowanie katalogów
- Historia zadań

## Licencja

MIT

---

**⚠️ Uwaga**: Ten program nie ma ograniczeń bezpieczeństwa. Użytkuj odpowiedzialnie!
