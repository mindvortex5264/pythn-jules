#!/bin/bash
set -e

echo "--- [FRONTEND HELPER] Setting up environment ---"
cd frontend

echo "[1/2] Installing and rebuilding npm dependencies..."
npm install
npm rebuild
echo "      Dependencies installed and rebuilt."

echo "[2/2] Executing command: $@"
echo "------------------------------------------------"

# Execute the command by constructing the full path to the binary
./node_modules/.bin/"$1" "${@:2}"
