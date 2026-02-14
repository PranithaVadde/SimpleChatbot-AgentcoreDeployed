"""
Configuration module for SimpleChatbot.

This module contains all configuration settings for the chatbot including
AWS Bedrock settings, model configurations, and chatbot parameters.
"""

import os
from typing import Dict
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class Config:
    """Configuration class for SimpleChatbot."""

    # AWS Configuration
    AWS_REGION: str = os.getenv("AWS_REGION", "us-east-1")
    AWS_PROFILE: str = os.getenv("AWS_PROFILE", "default")

    # Amazon Bedrock Anthropic Model Configuration
    # Model IDs for different Claude models
    MODEL_IDS: Dict[str, str] = {
        "sonnet-4.5": "us.anthropic.claude-sonnet-4-20250514-v1:0",
        "sonnet-4": "us.anthropic.claude-sonnet-4-20250514-v1:0",
        "haiku-3.5": "us.anthropic.claude-3-5-haiku-20241022-v1:0",
        "opus-4": "us.anthropic.claude-opus-4-20250514-v1:0",
    }

    # Default model
    DEFAULT_MODEL: str = os.getenv("DEFAULT_MODEL", "sonnet-4.5")

    # Model display names for UI
    MODEL_NAMES: Dict[str, str] = {
        "sonnet-4.5": "Claude Sonnet 4.5",
        "sonnet-4": "Claude Sonnet 4",
        "haiku-3.5": "Claude Haiku 3.5",
        "opus-4": "Claude Opus 4",
    }

    # System prompt for the chatbot
    SYSTEM_PROMPT: str = """You are a helpful, harmless, and honest AI assistant. 
You provide clear, accurate, and thoughtful responses to user questions. 
You are powered by Amazon Bedrock and Anthropic Claude models."""

    # Chatbot Settings
    MAX_TOKENS: int = int(os.getenv("MAX_TOKENS", "2048"))
    TEMPERATURE: float = 0.7
    TOP_P: float = 0.9
    CONVERSATION_HISTORY_LIMIT: int = int(
        os.getenv("CONVERSATION_HISTORY_LIMIT", "20")
    )

    # Flask Configuration
    FLASK_HOST: str = os.getenv("FLASK_HOST", "0.0.0.0")
    FLASK_PORT: int = int(os.getenv("FLASK_PORT", "5000"))
    FLASK_DEBUG: bool = os.getenv("FLASK_DEBUG", "False").lower() == "true"

    @classmethod
    def get_model_id(cls, model_key: str) -> str:
        """
        Get the full model ID for a given model key.

        Args:
            model_key: Short model key (e.g., 'sonnet-4.5')

        Returns:
            Full Bedrock model ID

        Raises:
            ValueError: If model key is not found
        """
        if model_key not in cls.MODEL_IDS:
            raise ValueError(
                f"Unknown model: {model_key}. "
                f"Available models: {', '.join(cls.MODEL_IDS.keys())}"
            )
        return cls.MODEL_IDS[model_key]

    @classmethod
    def get_model_name(cls, model_key: str) -> str:
        """
        Get the display name for a given model key.

        Args:
            model_key: Short model key (e.g., 'sonnet-4.5')

        Returns:
            Display name for the model
        """
        return cls.MODEL_NAMES.get(model_key, model_key)

    @classmethod
    def list_available_models(cls) -> Dict[str, str]:
        """
        Get a dictionary of all available models.

        Returns:
            Dictionary mapping model keys to display names
        """
        return cls.MODEL_NAMES.copy()
