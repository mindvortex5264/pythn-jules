#!/bin/bash
set -e

echo "--- [HELPER SCRIPT] Setting up environment ---"

# --- Step 1: Set up venv and install dependencies ---
echo "[1/3] Setting up Python virtual environment..."
mkdir -p backend/uploads/inventory_images
python3 -m venv backend/.venv
backend/.venv/bin/pip install -r backend/requirements.txt > /dev/null 2>&1
echo "      Dependencies installed."

# --- Step 2: Start PostgreSQL and fix permissions ---
echo "[2/3] Starting PostgreSQL and resetting DB..."
sudo systemctl start postgresql
sleep 3 # Wait for service to be ready

# Reset the database for a clean state on every run
sudo -u postgres psql -c "DROP DATABASE IF EXISTS goldshop;"
sudo -u postgres psql -c "CREATE DATABASE goldshop;"
sudo -u postgres psql -d goldshop -c "GRANT ALL ON SCHEMA public TO goldshop_user;"

# Ensure the database is migrated to the latest version before running commands
backend/.venv/bin/alembic -c backend/alembic.ini upgrade head
echo "      PostgreSQL started and DB reset & migrated."

# --- Step 3: Execute the command passed to the script ---
echo "[3/3] Executing command: $@"
echo "------------------------------------------------"

source backend/.venv/bin/activate
export PYTHONPATH=.
exec "$@"
