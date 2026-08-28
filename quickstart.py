#!/usr/bin/env python3
"""
Quick start script for Local AI Application
Checks dependencies and helps with setup
"""

import sys
import subprocess
import platform
import os


def check_python():
    """Check Python version"""
    print("✓ Python version:", sys.version.split()[0])
    if sys.version_info < (3, 9):
        print("❌ Python 3.9+ required")
        return False
    return True


def check_ollama():
    """Check if Ollama is installed and running"""
    try:
        result = subprocess.run(["ollama", "--version"], capture_output=True, text=True)
        if result.returncode == 0:
            print("✓ Ollama installed:", result.stdout.strip())
            return True
    except FileNotFoundError:
        print("❌ Ollama not installed")
        print("\n📥 Install Ollama:")
        print("   1. Go to https://ollama.ai")
        print("   2. Download and install for your OS")
        print("   3. Run: ollama pull mistral")
        return False
    except Exception as e:
        print(f"⚠️  Error checking Ollama: {e}")
        return False


def check_model():
    """Check if required model is downloaded"""
    try:
        result = subprocess.run(
            ["ollama", "list"],
            capture_output=True,
            text=True
        )
        if "mistral" in result.stdout:
            print("✓ Model 'mistral' found")
            return True
        else:
            print("❌ Model 'mistral' not downloaded")
            print("\n📥 Download model:")
            print("   Run: ollama pull mistral")
            return False
    except:
        return False


def check_dependencies():
    """Check Python dependencies"""
    try:
        import PyQt6
        print("✓ PyQt6 installed")
    except ImportError:
        print("❌ PyQt6 not installed")
        print("   Run: pip install -r requirements.txt")
        return False
    
    try:
        import cv2
        print("✓ OpenCV installed")
    except ImportError:
        print("⚠️  OpenCV not installed (image features will be limited)")
    
    try:
        import requests
        print("✓ Requests installed")
    except ImportError:
        print("❌ Requests not installed")
        return False
    
    return True


def start_application():
    """Start the main application"""
    try:
        from app.gui.main_window import MainWindow
        from PyQt6.QtWidgets import QApplication
        
        print("\n🚀 Starting Local AI Application...\n")
        
        app = QApplication(sys.argv)
        window = MainWindow()
        window.show()
        sys.exit(app.exec())
    except Exception as e:
        print(f"❌ Error starting application: {e}")
        return False


def main():
    """Main setup and startup"""
    print("\n" + "="*50)
    print("  LOCAL AI APPLICATION - QUICK START")
    print("="*50 + "\n")
    
    print("🔍 Checking requirements...\n")
    
    # Check Python
    if not check_python():
        sys.exit(1)
    
    # Check dependencies
    if not check_dependencies():
        print("\n❌ Missing Python dependencies")
        print("Run: pip install -r requirements.txt")
        sys.exit(1)
    
    # Check Ollama
    if not check_ollama():
        print("\n⚠️  Ollama not ready")
        sys.exit(1)
    
    # Check Model
    if not check_model():
        print("\n⚠️  Required model not found")
        sys.exit(1)
    
    print("\n✅ All checks passed!\n")
    
    # Start application
    start_application()


if __name__ == "__main__":
    main()
