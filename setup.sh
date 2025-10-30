#!/bin/bash

# setup.sh - Setup script for user_management tutorial verification
# This script sets up the Python environment for running the user_management tests

set -e  # Exit on error

echo "========================================"
echo "User Management Tutorial Setup"
echo "========================================"

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed"
    echo "Please install Python 3.7 or higher"
    exit 1
fi

echo "✓ Python 3 found: $(python3 --version)"

# Create virtual environment if it doesn't exist
if [ ! -d ".venv" ]; then
    echo ""
    echo "Creating Python virtual environment..."
    python3 -m venv .venv
    echo "✓ Virtual environment created"
else
    echo "✓ Virtual environment already exists"
fi

# Activate virtual environment
echo ""
echo "Activating virtual environment..."
source .venv/bin/activate
echo "✓ Virtual environment activated"

# Check Python version in venv
echo ""
echo "Python in venv: $(python --version)"

# Install requirements (if any external packages are needed in the future)
echo ""
echo "Installing requirements..."
if [ -f "requirements.txt" ]; then
    pip install --upgrade pip
    pip install -r requirements.txt
    echo "✓ Requirements installed"
else
    echo "✓ No external requirements (using Python standard library only)"
fi

echo ""
echo "========================================"
echo "Setup Complete!"
echo "========================================"
echo ""
echo "To activate the virtual environment, run:"
echo "  source .venv/bin/activate"
echo ""
echo "To run tests, execute:"
echo "  ./run_tests.sh"
echo ""
echo "To run individual test files:"
echo "  python test_quick_start.py"
echo "  python test_advanced_usage.py"
echo "  python test_comprehensive.py"
echo ""
