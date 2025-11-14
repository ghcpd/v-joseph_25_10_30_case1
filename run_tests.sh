#!/usr/bin/env bash
set -euo pipefail

# Activate venv if present (POSIX)
if [ -f .venv/bin/activate ]; then
  # shellcheck source=/dev/null
  . .venv/bin/activate
fi

# Run unittest discovery in test_files
python -m unittest discover -s test_files -p 'test_*.py'

echo "Tests finished."
