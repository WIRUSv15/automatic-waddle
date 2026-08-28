@echo off
REM Instalacja Local AI Application na Windows

echo.
echo ===============================================
echo  LOCAL AI SETUP - WINDOWS
echo ===============================================
echo.

echo Sprawdzam Python...
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python nie jest zainstalowany lub nie jest w PATH
    echo.
    echo Pobierz z: https://www.python.org
    echo Podczas instalacji ZAZNACZ "Add Python to PATH"
    pause
    exit /b 1
)

echo Sprawdzam Ollama...
ollama --version >nul 2>&1
if errorlevel 1 (
    echo WARNING: Ollama nie jest zainstalowany
    echo.
    echo Pobierz z: https://ollama.ai
    echo Po instalacji uruchom: ollama pull mistral
    echo.
    choice /C YN /M "Kontynuowac bez Ollama?"
    if errorlevel 2 exit /b 1
) else (
    echo Ollama znaleziona: 
    ollama --version
)

echo.
echo Instaluję zależności Python...
pip install -r requirements.txt

echo.
echo ===============================================
echo INSTALACJA ZAKONCZONA
echo ===============================================
echo.
echo Aby uruchomic aplikacje:
echo.
echo 1. TERMINAL 1 - Uruchom Ollama:
echo    ollama serve
echo.
echo 2. TERMINAL 2 - Uruchom aplikacje:
echo    python main.py
echo    LUB
echo    python quickstart.py (z sprawdzeniem)
echo.
echo ===============================================
pause
