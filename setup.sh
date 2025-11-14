#!/usr/bin/env bash
set -e

# Create venv (if not present)
python3 -m venv .venv
source .venv/bin/activate

# Install requirements
pip install -r requirements.txt
