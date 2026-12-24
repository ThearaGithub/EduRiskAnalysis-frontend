#!/usr/bin/env bash
set -e

cd "$(dirname "$0")"

if [ ! -f ".venv/bin/activate" ]; then
    echo "Could not find .venv. Create it with:"
    echo "  python3 -m venv .venv"
    echo "  .venv/bin/pip install -r requirements.txt"
    exit 1
fi

source .venv/bin/activate

echo "Starting EduRisk Analytics frontend at http://127.0.0.1:8501"
echo "Press Ctrl+C to stop the frontend."

streamlit run app.py --server.headless true --server.address 127.0.0.1
