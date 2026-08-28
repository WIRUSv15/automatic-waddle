#!/bin/bash
# Setup script for Local AI Application - Linux/macOS

echo ""
echo "==============================================="
echo "  LOCAL AI SETUP - LINUX/macOS"
echo "==============================================="
echo ""

# Check Python
echo "Checking Python..."
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 not found"
    echo ""
    echo "Install Python 3.9+:"
    echo "  Ubuntu/Debian: sudo apt-get install python3 python3-pip"
    echo "  macOS: brew install python3"
    exit 1
fi

PYTHON_VERSION=$(python3 --version | cut -d' ' -f2)
echo "✓ Python version: $PYTHON_VERSION"

# Check Ollama
echo ""
echo "Checking Ollama..."
if ! command -v ollama &> /dev/null; then
    echo "WARNING: Ollama not installed"
    echo ""
    echo "Download: https://ollama.ai"
    echo "After install run: ollama pull mistral"
    echo ""
    read -p "Continue without Ollama? (y/n) " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 1
    fi
else
    echo "✓ Ollama found:"
    ollama --version
fi

# Install dependencies
echo ""
echo "Installing Python dependencies..."
pip3 install -r requirements.txt

echo ""
echo "==============================================="
echo "SETUP COMPLETE"
echo "==============================================="
echo ""
echo "To run the application:"
echo ""
echo "1. TERMINAL 1 - Start Ollama:"
echo "   ollama serve"
echo ""
echo "2. TERMINAL 2 - Run application:"
echo "   python3 main.py"
echo "   OR"
echo "   python3 quickstart.py (with checks)"
echo ""
echo "==============================================="
