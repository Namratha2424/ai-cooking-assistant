#!/bin/bash

# AI Cooking Assistant Backend - Startup Script for macOS/Linux
# This script sets up and runs the backend API

echo ""
echo "============================================================"
echo "  AI Cooking Assistant Backend - Startup"
echo "============================================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "[ERROR] Python3 is not installed"
    echo "Please install Python from https://www.python.org/"
    exit 1
fi

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "[INFO] Creating virtual environment..."
    python3 -m venv venv
    if [ $? -ne 0 ]; then
        echo "[ERROR] Failed to create virtual environment"
        exit 1
    fi
fi

# Activate virtual environment
echo "[INFO] Activating virtual environment..."
source venv/bin/activate
if [ $? -ne 0 ]; then
    echo "[ERROR] Failed to activate virtual environment"
    exit 1
fi

# Check if dependencies are installed
pip show flask > /dev/null 2>&1
if [ $? -ne 0 ]; then
    echo "[INFO] Installing dependencies from requirements.txt..."
    pip install -r requirements.txt
    if [ $? -ne 0 ]; then
        echo "[ERROR] Failed to install dependencies"
        exit 1
    fi
fi

# Create .env file if it doesn't exist
if [ ! -f ".env" ]; then
    echo "[INFO] Creating .env file from template..."
    cp .env.example .env
fi

# Start the Flask server
echo ""
echo "============================================================"
echo "  Starting AI Cooking Assistant Backend"
echo "============================================================"
echo ""
echo "Server will be available at: http://localhost:5000"
echo "Health check endpoint: http://localhost:5000/api/v1/health"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

python app.py
