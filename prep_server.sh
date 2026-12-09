#!/bin/bash
set -e

APP_DIR="$HOME/flask-deployment"
VENV_DIR="$HOME/flask_venv"
LOG_DIR="$HOME/flask_logs"

echo "Installing Linux packages..."
sudo apt update
sudo apt install -y git python3 python3-pip python3-venv

echo "Creating folders..."
mkdir -p "$LOG_DIR"

echo "Creating the Python virtual environment..."
[ -d "$VENV_DIR" ] || python3 -m venv "$VENV_DIR"
"$VENV_DIR/bin/python" -m pip install --upgrade pip

echo "Installing dependencies from requirements.txt..."
"$VENV_DIR/bin/python" -m pip install -r "$APP_DIR/requirements.txt"

echo "Verifying the installation..."
"$VENV_DIR/bin/python" -c "import flask, geopy, requests, cryptography; print('All packages OK')"
echo "Prep completed."
