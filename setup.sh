#!/usr/bin/env bash
set -e

echo "== Hackiethon AI RPG setup (macOS/Linux) =="

if ! command -v python3 >/dev/null 2>&1; then
  echo "Python3 was not found in PATH."
  echo "Install Python 3.10+ and re-run this script."
  exit 1
fi

if [ ! -d ".venv" ]; then
  echo "Creating virtual environment in .venv..."
  python3 -m venv .venv
fi

echo "Installing dependencies..."
. .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt

echo ""
echo "Setup complete."
echo "Next steps:"
echo "1) Put your GROQ API key in .env.local (GROQ_API_KEY=...)"
echo "2) Run the game:"
echo "   python interface.py"
