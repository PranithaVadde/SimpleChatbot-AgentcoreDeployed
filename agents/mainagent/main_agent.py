"""
Mainagent for SimpleChatbot using Strands Agents and AWS Bedrock AgentCore Runtime.

This module implements the main agent application that processes chat requests
through AWS Bedrock Claude models via the AgentCore Runtime.
"""

import uuid
import time
from strands import Agent
from strands.models import BedrockModel
from bedrock_agentcore import BedrockAgentCoreApp
from .logger import logger
from .errors import (
    AgentError,
    ValidationError,
    TimeoutError,
    RateLimitError,
    BedrockAPIError
)
from .models import AgentRequest, AgentResponse, AgentConfiguration

# Initialize BedrockAgentCoreApp
app = BedrockAgentCoreApp()

# Load configuration from environment
config = AgentConfiguration.from_environment()

# Configure Bedrock model
bedrock_model = BedrockModel(
    model_id=config.model_id,
    region_name=config.region_name,
    temperature=config.temperature,
    max_tokens=config.max_tokens
)

# Initialize Strands Agent with Bedrock model
# IAM authentication is handled automatically via boto3
agent = Agent(model=bedrock_model)


@app.entrypoint
def handle_request(payload: dict) -> dict:
    """
    Main entrypoint for AgentCore Runtime.
    Receives requests from /invocations endpoint.
    
    Args:
        payload: Request payload containing message and optional metadata
        
    Returns:
        dict: Response containing agent's reply and metadata
    """
    # Generate unique request ID for correlation
    request_id = str(uuid.uuid4())
    start_time = time.time()
    
    try:
        # Parse and validate request using data model
        request = AgentRequest.from_json(payload)
        request.validate()
        
        # Log incoming request
        logger.log_request(request_id, request.message, request.metadata)
        
        # Process with agent - returns AgentResult
        result = agent(request.message)
        
        # Calculate latency
        latency_ms = (time.time() - start_time) * 1000
        
        # Log outgoing response
        logger.log_response(request_id, result.message, latency_ms)
        
        # Create response using data model
        response = AgentResponse(
            response=result.message,
            conversation_id=request.conversation_id,
            metadata={
                "model_id": config.model_id,
                "region": config.region_name,
                "latency_ms": latency_ms,
                **request.metadata
            }
        )
        
        # Return structured JSON response
        return response.to_json()
        
    except ValidationError as e:
        # Client error - invalid request
        logger.log_error(request_id, e)
        return e.to_json(), e.to_http_status()
        
    except TimeoutError as e:
        # Server error - processing timeout
        logger.log_error(request_id, e)
        return e.to_json(), e.to_http_status()
        
    except RateLimitError as e:
        # Rate limit - Bedrock throttling
        logger.log_error(request_id, e)
        return e.to_json(), e.to_http_status()
        
    except BedrockAPIError as e:
        # Server error - Bedrock API failure
        logger.log_error(request_id, e)
        return e.to_json(), e.to_http_status()
        
    except Exception as e:
        # Unexpected error - catch all
        logger.log_error(request_id, e)
        error = AgentError("INTERNAL_ERROR", "Internal server error", str(e))
        return error.to_json(), error.to_http_status()


@app.ping
def ping() -> dict:
    """
    Health check endpoint at GET /ping.
    
    Returns:
        dict: Health status
    """
    return {"status": "healthy"}


if __name__ == "__main__":
    app.run()
