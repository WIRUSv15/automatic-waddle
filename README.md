# 🤖 Advanced Local AI Desktop Application

Zaawansowany program AI z interfejsem graficznym (GUI) **działający 100% offline** na Twoim komputerze. 
Brak żadnych API - wszystko zainstalowane lokalnie.

**➡️ [QUICK START (5 min)](QUICKSTART.md)**

---

## ✨ Funkcjonalności

✅ **Chat AI (Mistral/Neural Chat)** - Bez ograniczeń bezpieczeństwa  
✅ **Przetwarzanie obrazów** - Detekcja twarzy, filtry, transformacje  
✅ **Analiza tekstu** - Sentyment, streszczanie, słowa kluczowe  
✅ **Analiza danych** - Statystyki, korelacje, anomalie  
✅ **Automatyzacja** - Poleceń systemowych, skrypty wsadowe  

**🔒 100% Offline** - Bez internetu, bez API, brak logów

---

## 📋 Wymagania

- Python 3.9+
- Ollama (lokalny LLM)
- 8GB RAM (16GB+ zalecane)
- Windows/Linux/macOS

---

## 🏃 Instalacja (30 sekund)

### Windows PowerShell
```powershell
# 1. Pobierz: https://ollama.ai i zainstaluj
# 2. ollama pull mistral
# 3. pip install -r requirements.txt
# 4. python main.py
```

### Linux/macOS
```bash
# 1. Pobierz: https://ollama.ai i zainstaluj
# 2. ollama pull mistral
# 3. pip3 install -r requirements.txt
# 4. python3 main.py
```

**Pełna instrukcja: [INSTALL.md](INSTALL.md)**

---

## 📦 Modele AI

| Model | Rozmiar | Szybkość | Jakość |
|-------|---------|----------|--------|
| **orca-mini** | 1.2GB | ⭐⭐⭐⭐⭐ | ⭐⭐ |
| **neural-chat** | 3GB | ⭐⭐⭐⭐ | ⭐⭐⭐ |
| **mistral** (recom.) | 4.1GB | ⭐⭐⭐ | ⭐⭐⭐⭐ |
| **llama2** | 7GB | ⭐⭐ | ⭐⭐⭐⭐⭐ |

```bash
ollama pull neural-chat  # Zamiast mistral
```

---

## 📁 Struktura

```
app/
├── ai/
│   ├── chat_engine.py        # 🤖 Ollama LLM
│   ├── image_processor.py    # 📸 Computer Vision
│   ├── text_analyzer.py      # 📝 NLP
│   ├── data_analyzer.py      # 📊 Data Science
│   └── automation.py         # ⚙️  Task Automation
└── gui/
    ├── main_window.py
    └── tabs/
        ├── chat_tab.py       # Główna zakładka
        ├── image_tab.py
        ├── text_tab.py
        ├── data_tab.py
        └── automation_tab.py

config.py                      # Konfiguracja (model, host)
helpers.py                     # OllamaClient, utilities
main.py                        # Punkt wejścia
quickstart.py                  # Uruchomienie z checks
```

---

## ⚙️ Konfiguracja

Edit `config.py`:

```python
# Zmień model
LOCAL_MODEL = "mistral"       # neural-chat, llama2, orca-mini

# Zmień host (jeśli Ollama na innym porcie)
OLLAMA_HOST = "http://localhost:11434"

# Temperatura (0-1, wyżej = bardziej kreatywna)
MODEL_TEMPERATURE = 0.7
```

---

## 🎮 Użytkowanie

### Chat
- Rozmowy z lokalnym AI
- Przełączanie między modelami
- Kontrola temperatury
- Historia konwersacji

### Przetwarzanie obrazów
- Wczytywanie zdjęć
- Detekcja twarzy
- Filtry (blur, grayscale, etc.)
- Transformacje

### Analiza tekstu
- Analiza sentymentu
- Streszczanie
- Ekstrakcja słów kluczowych
- Statystyki

### Analiza danych
- Import CSV
- Statystyki opisowe
- Macierz korelacji
- Detekcja anomalii

### Automatyzacja
- Wykonywanie poleceń
- Tworzenie skryptów
- Historia zadań

---

## 🆘 Problemy?

| Problem | Rozwiązanie |
|---------|------------|
| "Ollama is not running" | `ollama serve` w innym terminalu |
| "Model not found" | `ollama pull mistral` |
| Port 11434 zajęty | Zmień port w config.py |
| Aplikacja wolna | Użyj mniejszego modelu (neural-chat) |

Pełne FAQ: [INSTALL.md](INSTALL.md)

---

## 📚 Zasoby

- [Ollama Official](https://ollama.ai)
- [Mistral AI](https://mistral.ai)
- [PyQt6 Docs](https://doc.qt.io)
- [GitHub Repo](https://github.com/WIRUSv15/automatic-waddle)

---

## 📄 Licencja

MIT

---

**🎯 Kluczowe cechy:**
- ✅ 100% offline - brak połączenia z internetem
- ✅ Brak logów - całkowita prywatność
- ✅ Brak ograniczeń - odpowiada na wszystko
- ✅ Bezpłatne - open source
- ✅ Łatwe do instalacji - jeden skrypt

**Zacznij już teraz! 🚀** → [QUICKSTART.md](QUICKSTART.md)
