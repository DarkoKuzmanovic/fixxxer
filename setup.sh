#!/bin/bash
# Setup and run script for Fixxxer

if [ ! -d ".venv" ]; then
    echo "Creating virtual environment..."
    python -m venv .venv
fi

source .venv/bin/activate

echo "Installing requirements..."
pip install -r requirements.txt > /dev/null 2>&1

echo "Starting Fixxxer..."
python main.py
