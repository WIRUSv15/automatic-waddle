"""
Build script for PyInstaller
Tworzy standalone .exe z całą aplikacją
"""

import PyInstaller.__main__
import os
import shutil
from pathlib import Path

# Ścieżki
PROJECT_DIR = Path(__file__).parent
DIST_DIR = PROJECT_DIR / "dist"
BUILD_DIR = PROJECT_DIR / "build"

print("🔨 Building AI Assistant Pro...")
print("=" * 50)

# PyInstaller argumenty
args = [
    str(PROJECT_DIR / "main.py"),  # Main entry point
    "--name=AI-Assistant-Pro",  # Nazwa aplikacji
    "--onefile",  # Jeden plik .exe
    "--windowed",  # Bez konsoli (GUI only)
    "--icon=icon.ico" if (PROJECT_DIR / "icon.ico").exists() else "",  # Ikona (opcjonalna)
    f"--distpath={DIST_DIR}",
    f"--buildpath={BUILD_DIR}",
    "--hidden-import=PyQt6",
    "--hidden-import=duckduckgo_search",
    "--hidden-import=requests",
    "--hidden-import=cv2",
    "--hidden-import=numpy",
    "--hidden-import=pandas",
]

# Usuń puste stringi
args = [arg for arg in args if arg]

print(f"📦 Building with PyInstaller...")
print(f"Output: {DIST_DIR / 'AI-Assistant-Pro.exe'}")
print("=" * 50)

try:
    PyInstaller.__main__.run(args)
    print("\n✅ Build successful!")
    print(f"📁 Executable: {DIST_DIR / 'AI-Assistant-Pro.exe'}")
    print("\n🎉 Ready to use!")
    
except Exception as e:
    print(f"\n❌ Build failed: {e}")
    exit(1)

# Cleanup
print("\n🧹 Cleaning up...")
if BUILD_DIR.exists():
    shutil.rmtree(BUILD_DIR)
    print("✓ Build directory removed")

print("\n✅ All done! Your app is ready to distribute!")
