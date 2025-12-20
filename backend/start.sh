#!/bin/bash

# Activate virtual environment if it exists
if [ -d "../venv" ]; then
    source ../venv/bin/activate
elif [ -d "venv" ]; then
    source venv/bin/activate
fi

# Start the FastAPI server
uvicorn backend:app --reload --port 8000 --host 0.0.0.0

