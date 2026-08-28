# Advanced Local AI Desktop Application

Zaawansowany program AI z interfejsem graficznym (GUI) **działający 100% offline** na Twoim komputerze. Brak żadnych API - wszystko zainstalowane lokalnie.

## Funkcjonalności

✅ **Chat AI (Mistral/Neural Chat)** - Bez żadnych ograniczeń bezpieczeństwa  
✅ **Przetwarzanie obrazów** - Detekcja twarzy, filtry, transformacje  
✅ **Analiza tekstu** - Sentyment, streszczanie, słowa kluczowe  
✅ **Analiza danych** - Statystyki, korelacje, anomalie  
✅ **Automatyzacja zadań** - Wykonywanie poleceń, skrypty wsadowe  
✅ **100% Offline** - Bez internetu, bez API, brak logów

## Wymagania

- Python 3.9+
- Ollama (dla lokalnego LLM)
- 8GB RAM minimum (16GB zalecane)
- Windows/Linux/macOS

## 🚀 Szybka instalacja

### Krok 1: Zainstaluj Ollama

**Windows/macOS/Linux:**
Pobierz z: https://ollama.ai

Zainstaluj normalnie klikając instalator.

### Krok 2: Ściągnij model AI

Otwórz terminal/PowerShell i uruchom:

```bash
ollama pull mistral
```

Inne dostępne modele:
- `neural-chat` - Szybszy, leższy (3GB)
- `llama2` - Silny model (7GB)
- `orca-mini` - Mały model (1.2GB)

### Krok 3: Zainstaluj Python i zależności

```bash
# 1. Zainstaluj Python 3.9+ z https://www.python.org
#    Zaznacz "Add Python to PATH"

# 2. Przejdź do folderu projektu
cd C:\Users\kiler\PycharmProjects\copilot-worktrees\automatic-waddle\wirusv15-glowing-couscous

# 3. Zainstaluj wymagane biblioteki
pip install -r requirements.txt
```

### Krok 4: Uruchom aplikację

**Terminal 1** - Uruchom Ollama:
```bash
ollama serve
```
(Powinien się uruchomić automatycznie na Windows/macOS, na Linuxie uruchom ręcznie)

**Terminal 2** - Uruchom aplikację AI:
```bash
python main.py
```

## 📊 Struktura projektu

```
.
├── main.py                 # Punkt wejścia
├── config.py              # Konfiguracja (model, host)
├── requirements.txt       # Zależności Python
├── README.md             # Ten plik
├── app/
│   ├── ai/               # Moduły AI
│   │   ├── chat_engine.py        # Ollama LLM
│   │   ├── image_processor.py    # CV
│   │   ├── text_analyzer.py      # NLP
│   │   ├── data_analyzer.py      # Data Science
│   │   └── automation.py         # Tasks
│   └── gui/              # Interfejs PyQt6
│       ├── main_window.py
│       └── tabs/
│           ├── chat_tab.py       # 🔥 Ollama Chat
│           ├── image_tab.py
│           ├── text_tab.py
│           ├── data_tab.py
│           └── automation_tab.py
```

## 💻 Jak konfigurować?

Edit `config.py`:

```python
# Zmień model
LOCAL_MODEL = "mistral"  # neural-chat, llama2, orca-mini

# Zmień port (jeśli Ollama słucha na innym porcie)
OLLAMA_HOST = "http://localhost:11434"

# Temperatura odpowiedzi (0-100, wyżej = bardziej kreatywna)
MODEL_TEMPERATURE = 0.7
```

## 🎮 Jak korzystać?

1. **Chat tab** - Rozmowy z lokalnym AI
   - Przełączaj między modelami
   - Kontroluj temperaturę
   - Historia konwersacji

2. **Image Processing** - Przetwarzanie obrazów
   - Wczytaj zdjęcie
   - Detekcja twarzy
   - Filtry i transformacje

3. **Text Analysis** - Analiza tekstu
   - Sentyment
   - Streszczanie
   - Ekstrakcja słów kluczowych

4. **Data Analysis** - Analiza danych
   - Wczytaj CSV
   - Statystyki
   - Korelacje

5. **Automation** - Automatyzacja
   - Poleceń systemowych
   - Skrypty wsadowe
   - Historia zadań

## 🔧 Troubleshooting

### "Ollama is not running"
- Otwórz terminal
- `ollama serve`

### Model nie ładuje się
- Sprawdź czy model jest pobrany: `ollama list`
- Jeśli nie ma: `ollama pull mistral`

### Aplikacja działa wolno
- Użyj mniejszego modelu (neural-chat, orca-mini)
- Zmniejsz MAX_TOKENS w config.py

### Port 11434 zajęty
- Zmień port w config.py
- Lub zamknij inne aplikacje

## 📚 Modele AI

| Model | Rozmiar | Szybkość | Jakość |
|-------|---------|----------|--------|
| orca-mini | 1.2GB | ⭐⭐⭐⭐⭐ | ⭐⭐ |
| neural-chat | 3GB | ⭐⭐⭐⭐ | ⭐⭐⭐ |
| mistral | 4.1GB | ⭐⭐⭐ | ⭐⭐⭐⭐ |
| llama2 | 7GB | ⭐⭐ | ⭐⭐⭐⭐⭐ |

## Licencja

MIT

---

**🎯 Uwagi:**
- ✅ 100% Offline - brak połączenia z internetem
- ✅ Brak logów - prywatne
- ✅ Brak ograniczeń - odpowiada na wszystko
- ✅ Bezpłatne - open source

**Enjoy! 🚀**
