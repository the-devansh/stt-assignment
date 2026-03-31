#!/bin/bash

# Ensure virtual environment is activated (if exists)
if [ -d "venv" ]; then
    source venv/Scripts/activate || source venv/bin/activate
fi

# Run backend in the background
echo "Starting FastAPI Backend..."
python -m uvicorn app.main:app --port 8000 &

# Run frontend
echo "Starting Streamlit Frontend..."
streamlit run streamlit_app/ui.py
