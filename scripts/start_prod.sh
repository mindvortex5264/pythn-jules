#!/bin/bash
set -e

echo "--- Starting Application in Production Mode ---"

# --- 1. Set up Backend Environment ---
echo "[1/3] Setting up Python virtual environment..."
python3 -m venv backend/.venv
source backend/.venv/bin/activate
pip install -r backend/requirements.txt > /dev/null 2>&1
echo "      Backend environment ready."

# --- 2. Start PostgreSQL ---
echo "[2/3] Starting PostgreSQL service..."
sudo systemctl start postgresql
sleep 3
echo "      PostgreSQL started."

# --- 3. Migrate Database and Start Server ---
echo "[3/3] Migrating database to latest version..."
alembic -c backend/alembic.ini upgrade head
echo "      Database migrated."

echo "--- Starting Gunicorn server for FastAPI ---"
# Use Gunicorn for a production-ready server
pip install gunicorn > /dev/null 2>&1
gunicorn -w 4 -k uvicorn.workers.UvicornWorker -b 0.0.0.0:8000 backend.main:app
