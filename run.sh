#!/bin/bash
# Run Local AI Application - Linux/macOS

echo ""
echo "Starting Local AI Application..."
echo ""

echo "==========================================="
echo "IMPORTANT: If this is your first time,"
echo "please read INSTALL.md first!"
echo "==========================================="
echo ""

python3 main.py

if [ $? -ne 0 ]; then
    echo ""
    echo "ERROR: Application failed to start"
    echo "Try: python3 quickstart.py"
fi
