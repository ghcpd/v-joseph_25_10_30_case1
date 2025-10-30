#!/usr/bin/env bash
# Setup script to create a virtual environment and install requirements
python -m venv .venv
. .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt

echo "Environment setup complete. Activate with: source .venv/bin/activate"