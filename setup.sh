#!/usr/bin/env bash
# Setup virtualenv and install requirements
python -m venv .venv
. .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
