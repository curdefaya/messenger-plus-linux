#!/bin/bash
cd "$(dirname "$0")"

# Sprawdź czy venv istnieje i użyj go, jeśli tak
if [ -d "venv" ]; then
    echo "Using virtual environment..."
    ./venv/bin/python3 messenger_plus.py
else
    echo "Running with system python..."
    python3 messenger_plus.py
fi