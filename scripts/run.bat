@echo off
REM SimpleChatbot CLI Runner for Windows
REM This script activates the virtual environment, installs dependencies, and runs the CLI chatbot

echo SimpleChatbot CLI Runner
echo ========================

REM Set AWS credentials
call "%~dp0set_aws_credentials.bat"

REM Navigate to project root
cd /d "%~dp0\.."

REM Create virtual environment if it doesn't exist
if not exist "venv_new" (
    echo Creating virtual environment...
    py -m venv venv_new
)

REM Activate virtual environment
echo Activating virtual environment...
call venv_new\Scripts\activate.bat

REM Upgrade pip
echo Upgrading pip...
py -m pip install --upgrade pip >nul 2>&1

REM Install dependencies
echo Installing dependencies...
pip install -e . >nul 2>&1

REM Run CLI chatbot
echo.
echo Starting SimpleChatbot CLI...
echo Press Ctrl+C to exit
echo.
py -m simplechatbot.cli

REM Deactivate virtual environment
call venv_new\Scripts\deactivate.bat
