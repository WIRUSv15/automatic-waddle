# Instrukcja Instalacji - Local AI Desktop Application

## 🚀 Szybka instalacja (1 minut)

### Windows

1. **Zainstaluj Ollama**: https://ollama.ai (pobierz i kliknij installer)

2. **Ściągnij model** (PowerShell):
```powershell
ollama pull mistral
```

3. **Zainstaluj aplikację** (PowerShell):
```powershell
cd "folderwprojektem"
.\setup.bat
```

4. **Uruchom** (2 okna PowerShell):
```powershell
# Okno 1
ollama serve

# Okno 2
python main.py
```

---

### Linux/macOS

1. **Zainstaluj Ollama**: https://ollama.ai

2. **Ściągnij model**:
```bash
ollama pull mistral
```

3. **Zainstaluj aplikację**:
```bash
cd /folder/projektu
chmod +x setup.sh
./setup.sh
```

4. **Uruchom** (2 terminale):
```bash
# Terminal 1
ollama serve

# Terminal 2
python3 main.py
```

---

## 📋 Wymagania

| Component | Wymaganie | Zalecenie |
|-----------|-----------|-----------|
| **Python** | 3.9+ | 3.11+ |
| **RAM** | 8GB | 16GB+ |
| **Dysk** | 5GB | 10GB+ |
| **Procesor** | Dowolny | Modern multi-core |

---

## 🔧 Konfiguracja Ollama

### Modele do pobrania

```bash
# Najszybszy (1.2GB)
ollama pull orca-mini

# Szybki (3GB)
ollama pull neural-chat

# Polecany (4.1GB)
ollama pull mistral

# Najpotężniejszy (7GB)
ollama pull llama2
```

### Zmiana modelu w aplikacji

Edit `config.py`:
```python
LOCAL_MODEL = "neural-chat"  # zmień nazwę
```

Lub w GUI: Chat tab → Model selector

---

## 📦 Instalacja ręczna (jeśli script nie działa)

```bash
# 1. Utwórz virtual environment
python -m venv venv

# 2. Aktywuj (Windows)
venv\Scripts\activate
# Lub (Linux/macOS)
source venv/bin/activate

# 3. Zainstaluj dependencje
pip install -r requirements.txt

# 4. Uruchom
python main.py
```

---

## ❌ Rozwiązywanie problemów

### "Ollama is not running"
```bash
# Terminal 1
ollama serve
```
Czekaj aż pojawi się "Listening on localhost:11434"

### "Model not found"
```bash
ollama pull mistral
```

### "Connection refused"
- Zatrząsnij Ollama (Terminal 1)
- Sprawdź czy port 11434 jest wolny
- Zmień port w config.py

### Aplikacja działa wolno
- Użyj mniejszego modelu (orca-mini)
- Zamknij inne aplikacje
- Zwiększ RAM

### PyQt6 error
```bash
pip install --upgrade PyQt6
```

### Brakuje bibliotek
```bash
pip install -r requirements.txt --force-reinstall
```

---

## ✅ Weryfikacja instalacji

Uruchom plik quickstart.py:
```bash
python quickstart.py
```

Powinien:
✓ Znaleźć Python
✓ Znaleźć PyQt6
✓ Znaleźć Ollama
✓ Znaleźć model

---

## 🎯 Pierwsze kroki

1. Otwórz aplikację
2. Przejdź na zakładkę **Chat**
3. Sprawdź status połączenia (powinno być 🟢 Green)
4. Wpisz wiadomość i naciśnij Send

---

## 📚 Dodatkowe zasoby

- [Ollama Official](https://ollama.ai)
- [Mistral Model](https://mistral.ai)
- [PyQt6 Docs](https://doc.qt.io)
- [GitHub Issues](https://github.com/WIRUSv15/automatic-waddle)

---

## 🆘 Wsparcie

Jeśli coś nie działa:

1. Sprawdź czy Ollama działa: `ollama list`
2. Sprawdź port: `netstat -an | grep 11434`
3. Czytaj output w terminalu (mogą być ważne błędy)
4. Spróbuj inny model

---

**Enjoy your local AI! 🚀**
