# API Documentation

## Project Structure

```
src/simplechatbot/
├── __init__.py          # Package initialization
├── chatbot.py           # Core chatbot logic
├── config.py            # Configuration settings
├── cli.py               # CLI interface
└── web/                 # Web application
    ├── __init__.py
    ├── app.py           # Flask application
    ├── static/          # CSS, JS, images
    └── templates/       # HTML templates
```

## Core Modules

### config.py

Configuration module containing all settings for the chatbot.

**Key Classes:**

#### `Config`

Static configuration class with AWS and chatbot settings.

**Attributes:**
- `AWS_REGION`: AWS region for Bedrock (default: us-east-1)
- `AWS_PROFILE`: AWS profile to use (default: default)
- `MODEL_IDS`: Dictionary mapping model keys to Bedrock model IDs
- `DEFAULT_MODEL`: Default model to use (default: sonnet-4.5)
- `SYSTEM_PROMPT`: System prompt for the AI assistant
- `MAX_TOKENS`: Maximum tokens in response (default: 2048)
- `CONVERSATION_HISTORY_LIMIT`: Max messages to keep in history (default: 20)

**Methods:**
- `get_model_id(model_key: str) -> str`: Get full Bedrock model ID
- `get_model_name(model_key: str) -> str`: Get display name for model
- `list_available_models() -> Dict[str, str]`: Get all available models

### chatbot.py

Core chatbot implementation using Amazon Bedrock Converse API.

**Key Classes:**

#### `SimpleChatbot`

Main chatbot class for interacting with Claude models.

**Constructor:**
```python
SimpleChatbot(model_key: str = None, region: str = None)
```

**Parameters:**
- `model_key`: Model to use (e.g., 'sonnet-4.5'). Defaults to Config.DEFAULT_MODEL
- `region`: AWS region. Defaults to Config.AWS_REGION

**Methods:**

##### `get_response(user_message: str, max_tokens: int = None, temperature: float = None) -> str`

Get a response from the chatbot.

**Parameters:**
- `user_message`: User's input message
- `max_tokens`: Maximum tokens in response (optional)
- `temperature`: Temperature for generation (optional)

**Returns:**
- String containing the chatbot's response

**Raises:**
- `Exception`: If there's an error calling Bedrock API

**Example:**
```python
from simplechatbot import SimpleChatbot

chatbot = SimpleChatbot(model_key='sonnet-4.5')
response = chatbot.get_response("Hello, how are you?")
print(response)
```

##### `clear_history() -> None`

Clear the conversation history.

##### `get_history() -> List[Dict[str, Any]]`

Get the current conversation history.

**Returns:**
- List of message dictionaries

##### `set_model(model_key: str) -> None`

Change the model being used.

**Parameters:**
- `model_key`: New model key to use

**Raises:**
- `ValueError`: If model key is invalid

##### `chat_loop() -> None`

Run an interactive chat loop in the CLI. Useful for testing.

### cli.py

Command-line interface entry point.

**Functions:**

#### `main() -> None`

Main entry point for CLI application. Creates a chatbot instance and starts the interactive loop.

## Web Application

### app.py

Flask web application providing REST API and web interface.

**Routes:**

#### `GET /`

Render the main chat interface.

**Returns:**
- HTML page with chat interface

#### `POST /api/chat`

Handle chat messages from users.

**Request Body:**
```json
{
  "message": "user message text",
  "model": "model-key" (optional)
}
```

**Response:**
```json
{
  "response": "chatbot response",
  "model": "model-key",
  "model_name": "Model Display Name"
}
```

**Error Response:**
```json
{
  "error": "error message"
}
```

#### `POST /api/clear`

Clear conversation history for the current session.

**Response:**
```json
{
  "message": "History cleared successfully"
}
```

#### `GET /api/models`

Get list of available models.

**Response:**
```json
{
  "models": {
    "sonnet-4.5": "Claude Sonnet 4.5",
    "sonnet-4": "Claude Sonnet 4",
    "haiku-3.5": "Claude Haiku 3.5",
    "opus-4": "Claude Opus 4"
  }
}
```

#### `GET /health`

Health check endpoint.

**Response:**
```json
{
  "status": "healthy",
  "service": "SimpleChatbot"
}
```

## Usage Examples

### Basic Usage

```python
from simplechatbot import SimpleChatbot

# Create chatbot instance
chatbot = SimpleChatbot()

# Get a response
response = chatbot.get_response("What is Python?")
print(response)

# Continue conversation
response = chatbot.get_response("Tell me more about it")
print(response)

# Clear history
chatbot.clear_history()
```

### Using Different Models

```python
from simplechatbot import SimpleChatbot

# Use Claude Haiku 3.5 (faster, cheaper)
chatbot = SimpleChatbot(model_key='haiku-3.5')
response = chatbot.get_response("Quick question: what's 2+2?")

# Switch to Claude Opus 4 (more capable)
chatbot.set_model('opus-4')
response = chatbot.get_response("Explain quantum computing")
```

### Custom Configuration

```python
from simplechatbot import SimpleChatbot

# Create chatbot with custom settings
chatbot = SimpleChatbot(
    model_key='sonnet-4.5',
    region='us-west-2'
)

# Get response with custom parameters
response = chatbot.get_response(
    "Write a poem",
    max_tokens=500,
    temperature=0.9
)
```

### Web API Usage

```javascript
// Send a message
fetch('/api/chat', {
    method: 'POST',
    headers: {
        'Content-Type': 'application/json',
    },
    body: JSON.stringify({
        message: 'Hello!',
        model: 'sonnet-4.5'
    })
})
.then(response => response.json())
.then(data => console.log(data.response));

// Clear conversation
fetch('/api/clear', {
    method: 'POST',
    headers: {
        'Content-Type': 'application/json',
    }
})
.then(response => response.json())
.then(data => console.log(data.message));
```

## Error Handling

All methods include comprehensive error handling:

- **AWS Bedrock API Errors**: Caught and re-raised with descriptive messages
- **Invalid Model Keys**: Raises `ValueError` with available models
- **Network Errors**: Caught and reported with error details
- **Unexpected Response Format**: Handled gracefully with error messages

## Best Practices

1. **Reuse Chatbot Instances**: Create one instance and reuse it for multiple conversations
2. **Clear History Periodically**: Prevent context window overflow by clearing old messages
3. **Handle Errors Gracefully**: Always wrap API calls in try-except blocks
4. **Choose Appropriate Models**: Use Haiku for simple tasks, Opus for complex reasoning
5. **Monitor Token Usage**: Be aware of token limits and costs
6. **Use Environment Variables**: Store AWS credentials and configuration in environment variables

## Performance Considerations

- **Response Time**: Varies by model (Haiku: ~1-2s, Sonnet: ~2-4s, Opus: ~4-8s)
- **Token Limits**: Max tokens per request varies by model
- **Rate Limits**: AWS Bedrock has rate limits per account/region
- **Conversation History**: Longer history increases latency and token usage
