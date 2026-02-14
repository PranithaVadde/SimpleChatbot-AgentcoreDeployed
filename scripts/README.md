# Mainagent Deployment Guide

Complete guide for deploying SimpleChatbot's Mainagent to AWS Bedrock AgentCore Runtime.

## Table of Contents

- [Prerequisites](#prerequisites)
- [Quick Start](#quick-start)
- [Detailed Setup](#detailed-setup)
- [AgentCore CLI Commands](#agentcore-cli-commands)
- [Configuration Options](#configuration-options)
- [Local Testing](#local-testing)
- [Deployment](#deployment)
- [Monitoring](#monitoring)
- [Troubleshooting](#troubleshooting)
- [Security Best Practices](#security-best-practices)

## Prerequisites

### Required Software

1. **Python 3.10+**
   - Check version: `python --version`
   - Install from: https://www.python.org/downloads/

2. **AWS CLI**
   - Check version: `aws --version`
   - Install from: https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html

3. **uv Package Manager**
   - Check version: `uv --version`
   - Install from: https://docs.astral.sh/uv/getting-started/installation/

4. **AgentCore CLI**
   - Installed automatically by setup scripts
   - Manual install: `uvx bedrock-agentcore-starter-toolkit`

### AWS Account Requirements

1. **AWS Account** with access to:
   - Amazon Bedrock
   - AWS IAM
   - Amazon S3
   - AWS CodeBuild
   - Amazon CloudWatch

2. **Model Access**
   - Request access to Claude models in Amazon Bedrock console
   - Navigate to: Bedrock → Model access → Request model access
   - Enable: Claude Sonnet 4.5 (us.anthropic.claude-sonnet-4-5-20250929-v1:0)

### Required IAM Permissions

Your IAM user or role needs these permissions:

```json
{
  "Version": "2012-01-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "bedrock:CreateAgent",
        "bedrock:UpdateAgent",
        "bedrock:DeleteAgent",
        "bedrock:GetAgent",
        "bedrock:InvokeAgent",
        "bedrock:InvokeModel",
        "bedrock:InvokeModelWithResponseStream",
        "iam:CreateRole",
        "iam:AttachRolePolicy",
        "iam:PassRole",
        "iam:GetRole",
        "s3:CreateBucket",
        "s3:PutObject",
        "s3:GetObject",
        "codebuild:CreateProject",
        "codebuild:StartBuild",
        "codebuild:BatchGetBuilds",
        "logs:CreateLogGroup",
        "logs:CreateLogStream",
        "logs:PutLogEvents",
        "logs:DescribeLogStreams"
      ],
      "Resource": "*"
    }
  ]
}
```

## Quick Start

### macOS/Linux

```bash
# 1. Navigate to SimpleChatbot directory
cd SimpleChatbot

# 2. Run setup script
chmod +x scripts/setup_main_agents.sh
./scripts/setup_main_agents.sh

# 3. Deploy to AWS
uvx bedrock-agentcore-starter-toolkit launch

# 4. Test your agent
uvx bedrock-agentcore-starter-toolkit invoke '{"message": "Hello, how are you?"}'
```

### Windows

```cmd
REM 1. Navigate to SimpleChatbot directory
cd SimpleChatbot

REM 2. Run setup script
scripts\setup_main_agents.bat

REM 3. Deploy to AWS
uvx bedrock-agentcore-starter-toolkit launch

REM 4. Test your agent
uvx bedrock-agentcore-starter-toolkit invoke "{\"message\": \"Hello, how are you?\"}"
```

## Detailed Setup

### Step 1: Configure AWS Credentials

```bash
# Configure AWS CLI with your credentials
aws configure

# Verify credentials
aws sts get-caller-identity
```

### Step 2: Run Setup Script

The setup script will:
- Validate all prerequisites
- Install AgentCore CLI if needed
- Configure the agent for deployment
- Create necessary IAM roles

**macOS/Linux:**
```bash
./scripts/setup_main_agents.sh
```

**Windows:**
```cmd
scripts\setup_main_agents.bat
```

### Step 3: Review Configuration

The setup creates a configuration file at `.agentcore/config.json` with:
- Agent entrypoint path
- Deployment type (direct_code_deploy)
- Runtime version (PYTHON_3_13)
- IAM role ARNs

## AgentCore CLI Commands

### Configure Agent

```bash
# Interactive configuration
uvx bedrock-agentcore-starter-toolkit configure

# Non-interactive configuration
uvx bedrock-agentcore-starter-toolkit configure \
  --entrypoint agents/mainagent/main_agent.py \
  --deployment-type direct_code_deploy \
  --runtime PYTHON_3_13 \
  --non-interactive
```

### Deploy Agent

```bash
# Deploy to AWS
uvx bedrock-agentcore-starter-toolkit launch

# Deploy locally for testing
uvx bedrock-agentcore-starter-toolkit launch --local
```

### Invoke Agent

```bash
# Simple invocation
uvx bedrock-agentcore-starter-toolkit invoke '{"message": "Hello"}'

# With conversation ID
uvx bedrock-agentcore-starter-toolkit invoke \
  '{"message": "What is AI?", "conversation_id": "session-123"}'

# With metadata
uvx bedrock-agentcore-starter-toolkit invoke \
  '{"message": "Explain quantum computing", "metadata": {"user_id": "user-456"}}'
```

### Check Status

```bash
# View agent status
uvx bedrock-agentcore-starter-toolkit status

# View detailed configuration
uvx bedrock-agentcore-starter-toolkit status --verbose
```

### Destroy Agent

```bash
# Remove deployed agent
uvx bedrock-agentcore-starter-toolkit destroy

# Remove agent and IAM roles
uvx bedrock-agentcore-starter-toolkit destroy --remove-roles
```

## Configuration Options

### Memory Modes

Configure agent memory for conversation persistence:

```bash
uvx bedrock-agentcore-starter-toolkit configure \
  --memory-type session \
  --memory-ttl 3600
```

Options:
- `none`: No memory (stateless)
- `session`: Session-based memory (15-minute default TTL)
- `persistent`: Long-term memory storage

### VPC Networking

Deploy agent in a VPC for enhanced security:

```bash
uvx bedrock-agentcore-starter-toolkit configure \
  --vpc-id vpc-xxxxx \
  --subnet-ids subnet-xxxxx,subnet-yyyyy \
  --security-group-ids sg-xxxxx
```

### Lifecycle Settings

Configure agent lifecycle policies:

```bash
uvx bedrock-agentcore-starter-toolkit configure \
  --idle-timeout 900 \
  --max-concurrency 10
```

## Local Testing

Test your agent locally before deploying to AWS:

```bash
# Start local agent
uvx bedrock-agentcore-starter-toolkit launch --local

# In another terminal, test the agent
curl -X POST http://localhost:8080/invocations \
  -H "Content-Type: application/json" \
  -d '{"message": "Hello, world!"}'

# Test health endpoint
curl http://localhost:8080/ping
```

## Deployment

### Production Deployment

```bash
# 1. Deploy agent
uvx bedrock-agentcore-starter-toolkit launch

# 2. Verify deployment
uvx bedrock-agentcore-starter-toolkit status

# 3. Test deployed agent
uvx bedrock-agentcore-starter-toolkit invoke '{"message": "Production test"}'

# 4. Monitor logs
aws logs tail /aws/bedrock/agentcore/mainagent --follow
```

### Environment Variables

Configure the agent using environment variables:

```bash
export MODEL_ID="us.anthropic.claude-sonnet-4-5-20250929-v1:0"
export AWS_REGION="us-east-1"
export MAX_TOKENS="4096"
export TEMPERATURE="0.7"
```

Or create a `.env` file:

```env
MODEL_ID=us.anthropic.claude-sonnet-4-5-20250929-v1:0
AWS_REGION=us-east-1
MAX_TOKENS=4096
TEMPERATURE=0.7
SYSTEM_PROMPT=You are a helpful AI assistant.
```

## Monitoring

### CloudWatch Logs

View agent logs in CloudWatch:

```bash
# Tail logs in real-time
aws logs tail /aws/bedrock/agentcore/mainagent --follow

# View recent logs
aws logs tail /aws/bedrock/agentcore/mainagent --since 1h

# Filter logs by event type
aws logs tail /aws/bedrock/agentcore/mainagent \
  --filter-pattern '{ $.event_type = "error" }'
```

### Structured Logs

The agent emits structured JSON logs:

```json
{
  "timestamp": "2026-02-14T10:30:00.000Z",
  "event_type": "request",
  "request_id": "550e8400-e29b-41d4-a716-446655440000",
  "message": "User's message",
  "metadata": {}
}
```

Event types:
- `request`: Incoming requests
- `response`: Outgoing responses
- `error`: Errors and exceptions

### Metrics

Monitor agent performance:

```bash
# View invocation metrics
aws cloudwatch get-metric-statistics \
  --namespace AWS/Bedrock/AgentCore \
  --metric-name Invocations \
  --dimensions Name=AgentId,Value=<agent-id> \
  --start-time 2026-02-14T00:00:00Z \
  --end-time 2026-02-14T23:59:59Z \
  --period 3600 \
  --statistics Sum
```

## Troubleshooting

### Common Issues

#### 1. "AWS CLI not found"

**Solution:**
```bash
# Install AWS CLI
# macOS
brew install awscli

# Linux
curl "https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip" -o "awscliv2.zip"
unzip awscliv2.zip
sudo ./aws/install

# Windows
# Download from: https://awscli.amazonaws.com/AWSCLIV2.msi
```

#### 2. "uv not found"

**Solution:**
```bash
# macOS/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows (PowerShell)
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

#### 3. "AWS credentials not configured"

**Solution:**
```bash
aws configure
# Enter your AWS Access Key ID
# Enter your AWS Secret Access Key
# Enter your default region (e.g., us-east-1)
# Enter your default output format (json)
```

#### 4. "Model access denied"

**Solution:**
1. Go to AWS Bedrock console
2. Navigate to "Model access"
3. Click "Request model access"
4. Enable Claude Sonnet 4.5 model
5. Wait for approval (usually instant)

#### 5. "Deployment failed"

**Solution:**
```bash
# Check logs
uvx bedrock-agentcore-starter-toolkit status --verbose

# Verify IAM permissions
aws iam get-user

# Check CodeBuild logs
aws codebuild list-builds
aws codebuild batch-get-builds --ids <build-id>
```

#### 6. "Agent invocation timeout"

**Solution:**
- Check CloudWatch logs for errors
- Verify Bedrock model access
- Increase timeout in configuration
- Check network connectivity

### Debug Mode

Enable debug logging:

```bash
export AGENTCORE_DEBUG=true
uvx bedrock-agentcore-starter-toolkit launch --local
```

## Security Best Practices

### 1. IAM Roles

- Use least privilege principle
- Create separate roles for development and production
- Regularly audit IAM permissions
- Enable MFA for IAM users

### 2. Credentials

- Never commit AWS credentials to version control
- Use AWS IAM roles for EC2/ECS deployments
- Rotate credentials regularly
- Use AWS Secrets Manager for sensitive data

### 3. Network Security

- Deploy agents in private VPC subnets
- Use security groups to restrict access
- Enable VPC endpoints for AWS services
- Use AWS PrivateLink for Bedrock access

### 4. Data Protection

- Enable encryption at rest for S3 buckets
- Use HTTPS for all API calls
- Implement request validation
- Sanitize user inputs

### 5. Monitoring

- Enable CloudTrail for audit logging
- Set up CloudWatch alarms for errors
- Monitor invocation patterns
- Review logs regularly

### 6. Cost Management

- Set up billing alerts
- Monitor Bedrock token usage
- Use appropriate model sizes
- Implement rate limiting

## Additional Resources

- [AWS Bedrock AgentCore Documentation](https://docs.aws.amazon.com/bedrock-agentcore/)
- [Strands Agents Documentation](https://strandsagents.com/)
- [AWS Bedrock Pricing](https://aws.amazon.com/bedrock/pricing/)
- [SimpleChatbot Documentation](../docs/)

## Support

For issues or questions:
1. Check this documentation
2. Review CloudWatch logs
3. Check AWS Bedrock service health
4. Contact AWS Support

---

**Last Updated:** February 14, 2026
