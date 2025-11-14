#!/usr/bin/env bash
# Activate venv and run pytest
if [ -f .venv/bin/activate ]; then
  . .venv/bin/activate
fi
pytest -q
