#!/bin/bash

echo "========================================"
echo "Emotion Recognition Web Application"
echo "========================================"
echo ""

# Check if virtual environment exists
if [ ! -f ".venv/bin/activate" ]; then
    echo "Error: Virtual environment not found!"
    echo "Please create a virtual environment first:"
    echo "  python -m venv .venv"
    echo "  source .venv/bin/activate"
    echo "  pip install -r requirements.txt"
    exit 1
fi

# Activate virtual environment
echo "Activating virtual environment..."
source .venv/bin/activate

# Check if model exists
if [ ! -f "best_model_fast.keras" ]; then
    echo "Warning: Model file 'best_model_fast.keras' not found!"
    echo "Please ensure the model file is in the project directory."
    read -p "Press enter to continue anyway..."
fi

# Start the application
echo ""
echo "Starting Flask application..."
echo ""
python app.py
