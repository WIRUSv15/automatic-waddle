# 🚀 AI Assistant Pro - Standalone Application

**Gotowa do pobrania aplikacja desktopowa z dostępem do internetu**

✅ **Bez instalacji Pythona/Ollama**  
✅ **Pobiera aktualne dane z internetu**  
✅ **Asystent AI z web search**  
✅ **100% Ready-to-Use**

---

## ⚡ Szybki Start

### 1. Pobierz aplikację
- Pobierz najnowszą wersję: [AI-Assistant-Pro.exe](./releases)
- Rozmiar: ~200MB
- Wymaga Windows 7+

### 2. Uruchom
```
Kliknij 2x na AI-Assistant-Pro.exe
```

### 3. Gotowe!
Czekaj chwilkę na załadowanie, potem pisz pytania i otrz odpowiedzi z aktualnymi danymi z internetu.

---

## 🎯 Funkcjonalności

| Funkcja | Opis |
|---------|------|
| 💬 **AI Chat** | Rozmowy z AI + web search |
| 🔍 **Web Search** | Pobiera aktualne dane z internetu |
| 📸 **Obrazy** | Przetwarzanie i analiza zdjęć |
| 📝 **Tekst** | Analiza i klasyfikacja tekstu |
| 📊 **Dane** | Import CSV i analiza |
| ⚙️ **Automatyzacja** | Polecenia systemowe |

---

## 🌐 Jak działają źródła internetowe?

Aplikacja używa **DuckDuckGo** (bezpłatny, bez klucza) do wyszukiwania:

```
Twoje pytanie → Google/DuckDuckGo Search → Aktualne wyniki → AI odpowiedź
```

Przed każdą odpowiedzią AI pobiera najnowsze informacje z sieci!

---

## 💻 Wymagania

- **System**: Windows 7/8/10/11
- **RAM**: 4GB minimum (8GB zalecane)
- **Internet**: Wymagane (dla web search i AI)
- **Dysk**: 300MB wolnego miejsca

---

## 🔧 Konfiguracja

Edytuj `config.py` aby zmienić:

```python
# Wyłącz/włącz web search
ENABLE_WEB_SEARCH = True

# Liczba wyników wyszukiwania
SEARCH_RESULTS_COUNT = 5

# Timeout
REQUEST_TIMEOUT = 30
```

---

## 🛠️ Tworzenie aplikacji ze źródeł

```bash
# 1. Zainstaluj Python 3.9+
# 2. Zainstaluj zależności
pip install -r requirements.txt

# 3. Zainstaluj PyInstaller
pip install pyinstaller

# 4. Zbuduj aplikację
python build.py

# Wynik: dist/AI-Assistant-Pro.exe
```

---

## 🐛 Rozwiązywanie problemów

### "Nie mogę wyszukać w internecie"
- Sprawdź połączenie internetowe
- Firewall może blokować DuckDuckGo
- Spróbuj zmienić SEARCH_ENGINE w config.py

### "Aplikacja woła wolno"
- Pierwsze uruchomienie pobiera modele (~10 minut)
- Kolejne uruchomienia są szybkie
- Sprawdź prędkość internetu

### "AI nie odpowiada"
- Czekaj 10-30 sekund (zależy od internetu)
- Sprawdź czy internet działa
- Spróbuj krótsze pytanie

---

## 📚 Architektura

```
AI-Assistant-Pro.exe
├── AI Engine (HuggingFace API)
├── Web Search (DuckDuckGo)
├── GUI (PyQt6)
└── Modules:
    ├── Chat + Search
    ├── Image Processing
    ├── Text Analysis
    ├── Data Analysis
    └── Automation
```

---

## 🔐 Prywatność

- ✅ Nie przechowujemy historii
- ✅ Bez rejestracji
- ✅ Bez trackowania
- ❌ Wymaga internetu (do wyszukiwania)

---

## 📝 Licencja

MIT

---

**Wersja**: 3.0.0  
**Ostatnia aktualizacja**: 2026-08-28

Wbudowana w **Python** + **PyQt6** + **DuckDuckGo Search** + **HuggingFace**

Enjoy! 🤖✨
