@echo off
REM Uruchomienie Local AI Application - Windows

echo.
echo Starting Local AI Application...
echo.

echo ============================================
echo IMPORTANT: If this is your first time,
echo please read INSTALL.md first!
echo ============================================
echo.

python main.py

if errorlevel 1 (
    echo.
    echo ERROR: Application failed to start
    echo Try: python quickstart.py
    pause
)
