# 🚀 QUICK START - 5 minut!

## Dla Windows

```powershell
# 1. Zainstaluj Ollama
#    https://ollama.ai → pobierz i kliknij installer

# 2. Otwórz PowerShell i pobierz model
ollama pull mistral

# 3. Zainstaluj dependencje
pip install -r requirements.txt

# 4. Uruchom (2 okna PowerShell)
# Okno 1:
ollama serve

# Okno 2:
python main.py
```

---

## Dla Linux/macOS

```bash
# 1. Zainstaluj Ollama
#    https://ollama.ai

# 2. Pobierz model
ollama pull mistral

# 3. Zainstaluj dependencje
pip3 install -r requirements.txt

# 4. Uruchom (2 terminale)
# Terminal 1:
ollama serve

# Terminal 2:
python3 main.py
```

---

## ✅ Gotowe!

Aplikacja powinna się otworzyć. Przejdź na zakładkę **Chat** i zacznij pisać! 🎉

---

## 🎯 Dostępne modele

Zamiast `mistral` możesz użyć:
- `neural-chat` - szybszy (3GB)
- `orca-mini` - najmniejszy (1.2GB)
- `llama2` - najpotężniejszy (7GB)

```bash
ollama pull neural-chat
```

Potem zmień w `config.py`: `LOCAL_MODEL = "neural-chat"`

---

## ❓ Problemy?

1. **"Ollama is not running"** → otwórz Terminal 1 i uruchom `ollama serve`
2. **"Model not found"** → uruchom `ollama pull mistral`
3. **Python error** → upewnij się że Python 3.9+ jest zainstalowany

Więcej: czytaj **INSTALL.md**

---

**Enjoy! 🤖**
