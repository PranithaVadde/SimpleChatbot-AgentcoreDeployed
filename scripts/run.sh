#!/bin/bash
# SimpleChatbot CLI Runner for macOS/Linux
# This script activates the virtual environment, installs dependencies, and runs the CLI chatbot

set -e

echo "SimpleChatbot CLI Runner"
echo "========================"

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

# Run CLI chatbot
echo ""
echo "Starting SimpleChatbot CLI..."
echo "Press Ctrl+C to exit"
echo ""
python -m simplechatbot.cli

# Deactivate virtual environment
deactivate
