#!/bin/bash
# SimpleChatbot Web GUI Runner for macOS/Linux
# This script activates the virtual environment, installs dependencies, and launches the Flask web application

set -e

echo "SimpleChatbot Web GUI Runner"
echo "============================"

# Set AWS credentials
source "$(dirname "$0")/set_aws_credentials.sh"

# Navigate to project root
cd "$(dirname "$0")/.."

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip > /dev/null 2>&1

# Install dependencies
echo "Installing dependencies..."
pip install -e . > /dev/null 2>&1

# Run Flask web application
echo ""
echo "Starting SimpleChatbot Web GUI..."
echo "Opening browser at http://localhost:5000"
echo "Press Ctrl+C to stop the server"
echo ""

# Open browser after a short delay
(sleep 2 && open http://localhost:5000) &

# Start Flask app
python -m simplechatbot.web.app

# Deactivate virtual environment
deactivate
