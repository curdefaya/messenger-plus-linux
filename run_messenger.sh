#!/bin/bash
cd "$(dirname "$0")"

if [ -d "venv" ]; then
    # Uruchamiamy w tle (&) i przekierowujemy logi do nicości (> /dev/null)
    nohup ./venv/bin/python3 messenger_plus.py > /dev/null 2>&1 &
    echo "Messenger Plus is starting in background..."
    # Odłączamy proces od tego terminala
    disown
else
    nohup python3 messenger_plus.py > /dev/null 2>&1 &
    echo "Messenger Plus is starting in background..."
    disown
fi

# Skrypt kończy się od razu, terminal jest wolny
exit 0