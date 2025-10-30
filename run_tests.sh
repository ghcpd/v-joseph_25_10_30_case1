#!/usr/bin/env bash
set -e

# Activate venv if present
if [ -f .venv/bin/activate ]; then
  source .venv/bin/activate
elif [ -f .venv/Scripts/Activate.ps1 ]; then
  echo "Run PowerShell script .venv/Scripts/Activate.ps1 manually on Windows"
fi

pytest -q
