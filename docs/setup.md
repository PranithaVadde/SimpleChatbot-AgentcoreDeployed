# Setup Guide

## Prerequisites

- Python 3.8 or higher
- AWS account with Amazon Bedrock access
- AWS credentials configured (IAM user or role with Bedrock permissions)

## AWS Configuration

### 1. Enable Amazon Bedrock Models

Before using SimpleChatbot, you need to enable access to Anthropic Claude models in Amazon Bedrock:

1. Log in to the AWS Console
2. Navigate to Amazon Bedrock
3. Go to "Model access" in the left sidebar
4. Request access to the following models:
   - Claude Sonnet 4.5
   - Claude Sonnet 4
   - Claude Haiku 3.5
   - Claude Opus 4

### 2. Configure AWS Credentials

SimpleChatbot uses the default AWS profile. Configure your credentials using one of these methods:

**Option 1: AWS CLI**
```bash
aws configure
```

**Option 2: Environment Variables**
```bash
export AWS_ACCESS_KEY_ID=your_access_key
export AWS_SECRET_ACCESS_KEY=your_secret_key
export AWS_DEFAULT_REGION=us-east-1
```

**Option 3: IAM Role (for EC2/ECS)**

If running on AWS infrastructure, attach an IAM role with Bedrock permissions.

### 3. Required IAM Permissions

Your AWS credentials need the following permissions:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "bedrock:InvokeModel",
        "bedrock:InvokeModelWithResponseStream"
      ],
      "Resource": "arn:aws:bedrock:*::foundation-model/*"
    }
  ]
}
```

## Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd SimpleChatbot
```

### 2. Create Virtual Environment

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows:**
```cmd
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -e .
```

For development dependencies:
```bash
pip install -e ".[dev]"
```

## Configuration

### Environment Variables

Copy the example environment file:

```bash
cp .env.example .env
```

Edit `.env` to customize settings:

```env
# AWS Configuration
AWS_REGION=us-east-1
AWS_PROFILE=default

# Flask Configuration
FLASK_ENV=development
FLASK_DEBUG=False
FLASK_HOST=0.0.0.0
FLASK_PORT=5000

# Chatbot Configuration
DEFAULT_MODEL=sonnet-4.5
MAX_TOKENS=2048
CONVERSATION_HISTORY_LIMIT=20
```

## Running the Application

### CLI Mode (for testing)

**macOS/Linux:**
```bash
./scripts/run.sh
```

**Windows:**
```cmd
scripts\run.bat
```

Or directly:
```bash
python -m simplechatbot.cli
```

### Web GUI Mode

**macOS/Linux:**
```bash
./scripts/run_web.sh
```

**Windows:**
```cmd
scripts\run_web.bat
```

Or directly:
```bash
python -m simplechatbot.web.app
```

The web interface will be available at `http://localhost:5000`

## Troubleshooting

### "Access Denied" Error

- Ensure you have requested access to Claude models in Amazon Bedrock
- Verify your AWS credentials have the correct IAM permissions
- Check that you're using the correct AWS region (us-east-1 by default)

### "Model Not Found" Error

- Verify the model ID in `config.py` matches the available models in your region
- Some models may not be available in all regions

### Connection Timeout

- Check your internet connection
- Verify AWS service status
- Ensure no firewall is blocking AWS API calls

### Import Errors

- Ensure you've activated the virtual environment
- Reinstall dependencies: `pip install -e .`

## Next Steps

- Read the [API Documentation](api.md) to understand the code structure
- Check the [Deployment Guide](deployment.md) for production deployment
- Customize the system prompt in `src/simplechatbot/config.py`
