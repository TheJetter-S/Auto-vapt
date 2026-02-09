#!/bin/bash

# AutoVAPT Setup Script

echo "AutoVAPT Setup"
echo "=============="

# Check for Python 3
if ! command -v python3 &> /dev/null
then
    echo "[!] Python 3 could not be found. Please install Python 3."
    exit
fi

# Create virtual environment (optional but recommended)
echo "[*] Creating virtual environment (venv)..."
python3 -m venv venv
source venv/bin/activate

# Install dependencies
echo "[*] Installing dependencies..."
pip install -r requirements.txt

echo "[+] Setup complete! Run existing scans using:"
echo "    python3 main.py"
