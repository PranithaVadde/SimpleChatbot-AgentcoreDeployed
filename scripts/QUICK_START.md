# Quick Start Guide - Mainagent Deployment

Get your SimpleChatbot Mainagent deployed to AWS Bedrock AgentCore in minutes!

## Prerequisites Check

Before starting, ensure you have:
- ✅ Python 3.10+
- ✅ AWS CLI configured
- ✅ uv package manager
- ✅ AWS account with Bedrock access

## One-Command Deployment

### macOS/Linux

```bash
cd SimpleChatbot && \
chmod +x scripts/setup_main_agents.sh && \
./scripts/setup_main_agents.sh && \
uvx bedrock-agentcore-starter-toolkit launch
```

### Windows

```cmd
cd SimpleChatbot && scripts\setup_main_agents.bat && uvx bedrock-agentcore-starter-toolkit launch
```

## Test Your Agent

```bash
# Simple test
uvx bedrock-agentcore-starter-toolkit invoke '{"message": "Hello!"}'

# Expected response:
# {
#   "response": "Hello! How can I help you today?",
#   "conversation_id": "default",
#   "metadata": {
#     "model_id": "us.anthropic.claude-sonnet-4-5-20250929-v1:0",
#     "region": "us-east-1",
#     "latency_ms": 1234.56
#   }
# }
```

## Common Commands

```bash
# Check agent status
uvx bedrock-agentcore-starter-toolkit status

# View logs
aws logs tail /aws/bedrock/agentcore/mainagent --follow

# Test locally (before deploying)
uvx bedrock-agentcore-starter-toolkit launch --local

# Destroy agent
uvx bedrock-agentcore-starter-toolkit destroy
```

## What Just Happened?

1. **Setup Script** validated prerequisites and configured the agent
2. **AgentCore CLI** packaged your code and deployed to AWS
3. **AWS Services** provisioned:
   - IAM roles for agent execution
   - S3 bucket for code storage
   - CodeBuild project for deployment
   - CloudWatch log groups for monitoring
   - AgentCore Runtime for agent hosting

## Next Steps

- 📖 Read the [full documentation](README.md)
- 🔧 Configure [environment variables](README.md#environment-variables)
- 📊 Set up [monitoring](README.md#monitoring)
- 🔒 Review [security best practices](README.md#security-best-practices)

## Troubleshooting

### "AWS CLI not found"
```bash
# Install AWS CLI
curl "https://awscli.amazonaws.com/awscli-exe-linux-x86_64.zip" -o "awscliv2.zip"
unzip awscliv2.zip
sudo ./aws/install
```

### "uv not found"
```bash
# Install uv
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### "AWS credentials not configured"
```bash
aws configure
# Enter your AWS Access Key ID, Secret Key, and region
```

### "Model access denied"
1. Go to AWS Bedrock console
2. Click "Model access" in left sidebar
3. Click "Request model access"
4. Enable Claude Sonnet 4.5
5. Wait for approval (usually instant)

## Architecture

```
User Request
    ↓
SimpleChatbot Web GUI
    ↓
AgentCore Runtime (AWS)
    ↓
Mainagent (Your Code)
    ↓
Amazon Bedrock (Claude)
    ↓
Response
```

## Cost Estimate

Typical costs for moderate usage:
- **AgentCore Runtime**: ~$0.10/hour when active
- **Bedrock API**: ~$0.003 per 1K input tokens, ~$0.015 per 1K output tokens
- **CloudWatch Logs**: ~$0.50/GB ingested
- **S3 Storage**: ~$0.023/GB/month

**Example:** 1000 requests/day ≈ $5-10/month

## Support

Need help? Check:
1. [Full Documentation](README.md)
2. [AWS Bedrock Documentation](https://docs.aws.amazon.com/bedrock/)
3. [Strands Agents Documentation](https://strandsagents.com/)

---

**Ready to deploy?** Run the one-command deployment above! 🚀
