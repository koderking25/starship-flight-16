#!/bin/zsh
# Double-click to open the Starship Flight 16 tracker.
cd "$(dirname "$0")"
PORT=8016
if ! lsof -i :$PORT >/dev/null 2>&1; then
  python3 serve.py >/dev/null 2>&1 &
  sleep 1
fi
open "http://localhost:$PORT/"
