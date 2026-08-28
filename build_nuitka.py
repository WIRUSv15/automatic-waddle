"""
Build script using Nuitka (compiles to native .exe)
Lepsze niż PyInstaller - rzeczywisty executable
"""

import subprocess
import os
import sys
from pathlib import Path


def build_with_nuitka():
    """Build with Nuitka compiler"""
    
    project_dir = Path(__file__).parent
    main_file = project_dir / "main.py"
    
    print("=" * 60)
    print("🔨 Building Advanced AI with Nuitka")
    print("=" * 60)
    print()
    
    # Nuitka arguments
    nuitka_args = [
        "python", "-m", "nuitka",
        "--onefile",  # One executable
        "--windows-disable-console",  # No console window
        "--include-package=PyQt6",
        "--include-package=requests",
        "--include-package=beautifulsoup4",
        "--include-package=duckduckgo_search",
        "--include-package=lxml",
        "--remove-output",  # Clean up build files
        "--output-dir=dist",
        f"--output-filename=AdvancedAI.exe",
        str(main_file)
    ]
    
    print(f"📦 Compiling {main_file.name}...")
    print()
    
    try:
        result = subprocess.run(nuitka_args, check=True)
        
        exe_path = project_dir / "dist" / "AdvancedAI.exe"
        
        if exe_path.exists():
            size_mb = exe_path.stat().st_size / (1024 * 1024)
            print()
            print("=" * 60)
            print("✅ BUILD SUCCESSFUL!")
            print("=" * 60)
            print(f"📍 Location: {exe_path}")
            print(f"📊 Size: {size_mb:.1f} MB")
            print()
            print("Ready to use! No Python needed!")
            print()
            return True
        else:
            print("❌ Build failed - executable not found")
            return False
    
    except subprocess.CalledProcessError as e:
        print(f"❌ Build failed: {e}")
        return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False


if __name__ == "__main__":
    success = build_with_nuitka()
    sys.exit(0 if success else 1)
