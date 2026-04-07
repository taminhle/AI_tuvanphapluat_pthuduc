#!/bin/bash

# AI Legal Consultation System - One Click Installer
# UBND Phùòng Thù Ðùc - Quân 9

echo "========================================"
echo "   AI Legal Consultation System"
echo "   UBND Phùòng Thù Ðùc - Quân 9"
echo "   One Click Installation"
echo "========================================"
echo

echo "[1/5] Checking Python installation..."
if ! command -v python3 &> /dev/null; then
    echo "Python not found. Installing Python..."
    if command -v apt-get &> /dev/null; then
        sudo apt-get update
        sudo apt-get install python3 python3-pip -y
    elif command -v brew &> /dev/null; then
        brew install python3
    else
        echo "Please install Python from https://www.python.org/downloads/"
        exit 1
    fi
fi
echo "Python found."

echo
echo "[2/5] Installing dependencies..."
pip3 install -r requirements-production.txt

echo
echo "[3/5] Creating directories..."
mkdir -p storage logs static

echo
echo "[4/5] Starting production server..."
echo "Server will start at: http://localhost:8000"
echo "Press Ctrl+C to stop the server."
echo

python3 production_api.py
