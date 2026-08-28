@echo off
REM Build Standalone AI Assistant Pro - Windows

echo.
echo ================================================
echo   BUILDING AI ASSISTANT PRO (Standalone .exe)
echo ================================================
echo.

echo Checking Python...
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python not found
    echo Please install Python 3.9+ from https://www.python.org
    pause
    exit /b 1
)

echo Checking PyInstaller...
python -m pip show pyinstaller >nul 2>&1
if errorlevel 1 (
    echo Installing PyInstaller...
    python -m pip install pyinstaller
)

echo.
echo Installing requirements...
python -m pip install -r requirements.txt

echo.
echo ================================================
echo   BUILDING APPLICATION...
echo ================================================
echo.

python build.py

echo.
if exist "dist\AI-Assistant-Pro.exe" (
    echo ================================================
    echo   BUILD SUCCESSFUL!
    echo ================================================
    echo.
    echo Executable: dist\AI-Assistant-Pro.exe
    echo Rozmiar: ~200MB
    echo.
    echo Ready to distribute!
    echo ================================================
) else (
    echo ERROR: Build failed
    exit /b 1
)

pause
