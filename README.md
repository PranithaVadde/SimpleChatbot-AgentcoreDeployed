<div align="center">

# 🤖 SimpleChatbot

### Production-Ready AI Chatbot Powered by Amazon Bedrock

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![AWS Bedrock](https://img.shields.io/badge/AWS-Bedrock-orange.svg)](https://aws.amazon.com/bedrock/)
[![Flask](https://img.shields.io/badge/Flask-3.1.0-lightgrey.svg)](https://flask.palletsprojects.com/)
[![Code Style](https://img.shields.io/badge/code%20style-PEP%208-blue.svg)](https://www.python.org/dev/peps/pep-0008/)

[Features](#-features) • [Quick Start](#-quick-start) • [Installation](#-installation) • [Usage](#-usage) • [Documentation](#-documentation) • [Deployment](#-deployment)

</div>

---

## 📋 Overview

SimpleChatbot is a production-ready conversational AI application that leverages Amazon Bedrock's Anthropic Claude models. Built with Python and Flask, it offers both a modern web interface and a CLI for seamless interaction with state-of-the-art language models.

### 🎯 Key Highlights

- **Enterprise-Grade Architecture**: Built following Python best practices with src layout and proper packaging
- **Multiple AI Models**: Seamlessly switch between Claude Sonnet 4.5, Sonnet 4, Haiku 3.5, and Opus 4
- **Dual Interface**: Professional web GUI and efficient CLI for different use cases
- **AWS Native**: Fully integrated with Amazon Bedrock using boto3 SDK
- **Security First**: Environment-based credential management, no hardcoded secrets
- **Cross-Platform**: Works on Windows, macOS, and Linux with dedicated scripts

## ✨ Features

### 🎨 Web Interface
- **Modern UI**: Responsive design with Amazon color scheme
- **Real-Time Chat**: Instant message streaming and response handling
- **Model Selector**: Easy switching between Claude models
- **Conversation History**: Maintains context across multiple turns
- **Mobile Friendly**: Optimized for all screen sizes
- **Error Handling**: User-friendly error messages and loading states

### 💻 CLI Interface
- **Rich Console**: Beautiful terminal UI with syntax highlighting
- **Quick Testing**: Ideal for development and debugging
- **Lightweight**: Minimal resource usage for rapid interactions

### 🔧 Technical Features
- **Conversation API**: Uses Amazon Bedrock Converse API for optimal performance
- **Error Recovery**: Comprehensive exception handling and logging
- **Configurable**: Easy customization of models, prompts, and parameters
- **Type Safety**: Full type hints throughout the codebase
- **Documentation**: Extensive inline documentation and external guides

## 🚀 Quick Start

### Prerequisites

Before you begin, ensure you have:

- **Python 3.8+** installed ([Download](https://www.python.org/downloads/))
- **AWS Account** with Amazon Bedrock access enabled
- **AWS Credentials** configured with appropriate permissions
- **Internet Connection** for AWS API calls

### AWS Setup

1. **Enable Bedrock Models**: In AWS Console, navigate to Amazon Bedrock and request access to Anthropic Claude models
2. **Configure Credentials**: Set up AWS credentials using one of these methods:
   - AWS CLI: `aws configure`
   - Environment variables (see `scripts/set_aws_credentials.*.example`)
   - IAM role (for EC2/ECS deployments)

Required IAM permissions:
```json
{
  "Version": "2012-10-17",
  "Statement": [{
    "Effect": "Allow",
    "Action": [
      "bedrock:InvokeModel",
      "bedrock:InvokeModelWithResponseStream"
    ],
    "Resource": "arn:aws:bedrock:*::foundation-model/anthropic.claude*"
  }]
}
```

## 📦 Installation

### Option 1: Quick Start (Recommended)

```bash
# Clone the repository
git clone https://github.com/PranithaVadde/simplebot_vibecoding.git
cd simplebot_vibecoding

# Run the web interface (auto-installs dependencies)
# Windows
scripts\run_web.bat

# macOS/Linux
chmod +x scripts/run_web.sh
./scripts/run_web.sh
```

The web interface will automatically open at `http://localhost:5000`

### Option 2: Manual Installation

```bash
# Clone the repository
git clone https://github.com/PranithaVadde/simplebot_vibecoding.git
cd simplebot_vibecoding

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate

# Install dependencies
pip install -e .

# Run the application
python -m simplechatbot.web.app
```

### Option 3: Development Installation

```bash
# Install with development dependencies
pip install -e ".[dev]"

# Run tests
pytest

# Format code
black src/

# Lint code
flake8 src/
```

## 💡 Usage

### Web Interface

Start the web application:

```bash
# Windows
scripts\run_web.bat

# macOS/Linux
./scripts/run_web.sh
```

**Features:**
- Select your preferred Claude model from the dropdown
- Type your message and press Enter or click Send
- View conversation history with clear message formatting
- See loading indicators during API calls
- Receive error notifications if something goes wrong

**Keyboard Shortcuts:**
- `Enter`: Send message
- `Shift + Enter`: New line in message

### CLI Interface

For quick testing and development:

```bash
# Windows
scripts\run.bat

# macOS/Linux
./scripts/run.sh

# Or directly
python -m simplechatbot.cli
```

**CLI Commands:**
- Type your message and press Enter
- Type `quit`, `exit`, or `q` to end the session
- Conversation history is maintained during the session

### Programmatic Usage

Import and use SimpleChatbot in your Python code:

```python
from simplechatbot import SimpleChatbot

# Initialize chatbot
chatbot = SimpleChatbot(model="sonnet-4.5")

# Get a response
response = chatbot.get_response("What is machine learning?")
print(response)

# Continue conversation with context
response = chatbot.get_response("Can you explain it simply?")
print(response)

# Clear conversation history
chatbot.conversation_history.clear()
```

## ⚙️ Configuration

### Model Selection

Available models (configured in `src/simplechatbot/config.py`):

| Model | ID | Best For | Speed | Cost |
|-------|-----|----------|-------|------|
| **Claude Sonnet 4.5** | `us.anthropic.claude-sonnet-4-20250514-v1:0` | Balanced performance | Fast | Medium |
| **Claude Sonnet 4** | `us.anthropic.claude-sonnet-4-20250514-v1:0` | Complex reasoning | Medium | Medium |
| **Claude Haiku 3.5** | `us.anthropic.claude-3-5-haiku-20241022-v1:0` | Quick responses | Fastest | Low |
| **Claude Opus 4** | `us.anthropic.claude-opus-4-20250514-v1:0` | Advanced tasks | Slower | High |

### Environment Variables

Create a `.env` file (see `.env.example`):

```bash
AWS_REGION=us-east-1
AWS_PROFILE=default
MAX_TOKENS=4096
CONVERSATION_HISTORY_LIMIT=10
```

### Custom Configuration

Edit `src/simplechatbot/config.py` to customize:

- **System Prompt**: Modify the AI assistant's behavior
- **AWS Region**: Change the Bedrock service region
- **Token Limits**: Adjust response length
- **History Size**: Control conversation context length

## 📁 Project Structure

```
SimpleChatbot/
├── README.md                      # Project documentation
├── LICENSE                        # MIT License
├── .gitignore                     # Git ignore patterns
├── .env.example                   # Environment variables template
├── pyproject.toml                 # Project configuration and dependencies
├── MANIFEST.in                    # Package manifest
├── RELEASE_NOTES.md              # Version history
├── scripts/                       # Convenience scripts
│   ├── run.sh                    # CLI runner (macOS/Linux)
│   ├── run.bat                   # CLI runner (Windows)
│   ├── run_web.sh                # Web GUI runner (macOS/Linux)
│   ├── run_web.bat               # Web GUI runner (Windows)
│   ├── set_aws_credentials.sh.example
│   ├── set_aws_credentials.bat.example
│   └── README_CREDENTIALS.md
├── src/                          # Source code
│   └── simplechatbot/
│       ├── __init__.py           # Package initialization
│       ├── chatbot.py            # Core chatbot logic
│       ├── config.py             # Configuration settings
│       ├── cli.py                # CLI interface
│       └── web/                  # Web application
│           ├── __init__.py
│           ├── app.py            # Flask application
│           ├── static/           # Static assets
│           │   ├── css/style.css
│           │   ├── js/chat.js
│           │   └── images/logo.svg
│           └── templates/        # HTML templates
│               ├── base.html
│               └── index.html
├── docs/                         # Documentation
│   ├── setup.md                  # Setup instructions
│   ├── api.md                    # API documentation
│   └── deployment.md             # Deployment guide
└── test_chatbot.py               # Test script
```

## 🚢 Deployment

### Local Development

```bash
# Start development server
python -m simplechatbot.web.app

# Access at http://localhost:5000
```

### Production Deployment

#### AWS EC2

```bash
# Install dependencies
sudo yum update -y
sudo yum install python3 python3-pip git -y

# Clone and setup
git clone https://github.com/PranithaVadde/simplebot_vibecoding.git
cd simplebot_vibecoding
python3 -m venv venv
source venv/bin/activate
pip install -e .

# Run with production server (gunicorn)
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 simplechatbot.web.app:app
```

#### Docker

```dockerfile
FROM python:3.11-slim

WORKDIR /app
COPY . .

RUN pip install --no-cache-dir -e .

EXPOSE 5000

CMD ["python", "-m", "simplechatbot.web.app"]
```

```bash
# Build and run
docker build -t simplechatbot .
docker run -p 5000:5000 \
  -e AWS_ACCESS_KEY_ID=your_key \
  -e AWS_SECRET_ACCESS_KEY=your_secret \
  -e AWS_REGION=us-east-1 \
  simplechatbot
```

#### AWS Elastic Beanstalk

```bash
# Install EB CLI
pip install awsebcli

# Initialize and deploy
eb init -p python-3.11 simplechatbot
eb create simplechatbot-env
eb deploy
```

#### Serverless (AWS Lambda + API Gateway)

See [Deployment Guide](docs/deployment.md) for detailed serverless deployment instructions.

## 📚 Documentation

- **[Setup Guide](docs/setup.md)**: Detailed installation and configuration
- **[API Documentation](docs/api.md)**: API reference and code examples
- **[Deployment Guide](docs/deployment.md)**: Production deployment strategies

## 🔒 Security

- **No Hardcoded Credentials**: All sensitive data managed via environment variables
- **IAM Best Practices**: Follows AWS least-privilege principle
- **Input Validation**: Sanitizes user inputs before processing
- **Error Handling**: Prevents information leakage in error messages
- **HTTPS Ready**: Supports SSL/TLS for production deployments

## 🧪 Testing

```bash
# Run test script
python test_chatbot.py

# Expected output: Successful conversation with Claude model
```

## 🤝 Contributing

Contributions are welcome! Please follow these guidelines:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🏷️ Tags

`amazon-bedrock` `chatbot` `python` `flask` `aws` `anthropic` `claude` `ai` `machine-learning` `conversational-ai` `llm` `boto3` `web-application` `cli` `production-ready`

## 🙏 Acknowledgments

- **Amazon Web Services**: For providing Amazon Bedrock service
- **Anthropic**: For developing Claude AI models
- **Build the Builder Workshop**: This project was created as part of the workshop

## 📞 Support

For issues, questions, or contributions:
- **Issues**: [GitHub Issues](https://github.com/PranithaVadde/simplebot_vibecoding/issues)
- **Discussions**: [GitHub Discussions](https://github.com/PranithaVadde/simplebot_vibecoding/discussions)

## 📊 Project Status

![GitHub last commit](https://img.shields.io/github/last-commit/PranithaVadde/simplebot_vibecoding)
![GitHub issues](https://img.shields.io/github/issues/PranithaVadde/simplebot_vibecoding)
![GitHub stars](https://img.shields.io/github/stars/PranithaVadde/simplebot_vibecoding)

---

<div align="center">

**Built with ❤️ using Amazon Bedrock and Python**

[⬆ Back to Top](#-simplechatbot)

</div>
