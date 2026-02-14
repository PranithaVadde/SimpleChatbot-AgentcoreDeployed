"""
Data models for Mainagent requests, responses, and configuration.

Provides structured data classes for type safety and validation.
"""

import os
from datetime import datetime
from typing import Dict, Any, Optional
from dataclasses import dataclass, field


@dataclass
class AgentRequest:
    """
    Represents an incoming request to the agent.
    
    Attributes:
        message: User's message (required)
        conversation_id: Conversation identifier (optional)
        metadata: Additional metadata (optional)
    """
    message: str
    conversation_id: Optional[str] = "default"
    metadata: Dict[str, Any] = field(default_factory=dict)
    
    def validate(self) -> None:
        """
        Validate request structure.
        
        Raises:
            ValueError: If validation fails
        """
        if not self.message or not self.message.strip():
            raise ValueError("Message cannot be empty")
        
        if len(self.message) > 10000:
            raise ValueError("Message exceeds maximum length of 10000 characters")
    
    @classmethod
    def from_json(cls, json_data: Dict[str, Any]) -> "AgentRequest":
        """
        Parse request from JSON.
        
        Args:
            json_data: JSON data dictionary
            
        Returns:
            AgentRequest instance
        """
        return cls(
            message=json_data.get("message", ""),
            conversation_id=json_data.get("conversation_id", "default"),
            metadata=json_data.get("metadata", {})
        )


@dataclass
class AgentResponse:
    """
    Represents an outgoing response from the agent.
    
    Attributes:
        response: Agent's response text (required)
        conversation_id: Conversation identifier (required)
        metadata: Response metadata (required)
    """
    response: str
    conversation_id: str
    metadata: Dict[str, Any]
    
    def to_json(self) -> Dict[str, Any]:
        """
        Convert response to JSON.
        
        Returns:
            dict: Response in JSON format
        """
        return {
            "response": self.response,
            "conversation_id": self.conversation_id,
            "metadata": {
                **self.metadata,
                "timestamp": datetime.utcnow().isoformat()
            }
        }


@dataclass
class AgentConfiguration:
    """
    Agent configuration settings.
    
    Attributes:
        model_id: Bedrock model identifier
        region_name: AWS region name
        max_tokens: Maximum tokens to generate
        temperature: Sampling temperature
        system_prompt: System prompt for the agent
    """
    model_id: str = "us.anthropic.claude-sonnet-4-5-20250929-v1:0"
    region_name: str = "us-east-1"
    max_tokens: int = 4096
    temperature: float = 0.7
    system_prompt: str = "You are a helpful AI assistant."
    
    @classmethod
    def from_environment(cls) -> "AgentConfiguration":
        """
        Load configuration from environment variables.
        
        Returns:
            AgentConfiguration instance with values from environment
        """
        return cls(
            model_id=os.getenv("MODEL_ID", cls.model_id),
            region_name=os.getenv("AWS_REGION", cls.region_name),
            max_tokens=int(os.getenv("MAX_TOKENS", str(cls.max_tokens))),
            temperature=float(os.getenv("TEMPERATURE", str(cls.temperature))),
            system_prompt=os.getenv("SYSTEM_PROMPT", cls.system_prompt)
        )
