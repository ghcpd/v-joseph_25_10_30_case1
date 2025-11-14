#!/usr/bin/env bash
set -euo pipefail

# Create a virtual environment in .venv and install dependencies from requirements.txt
python3 -m venv .venv

# Activate the venv (POSIX)
# shellcheck source=/dev/null
. .venv/bin/activate

pip install --upgrade pip
if [ -f requirements.txt ]; then
  pip install -r requirements.txt
fi

echo "Virtual environment created and dependencies installed."
