"""
SimpleChatbot - A production-ready Python chatbot powered by Amazon Bedrock Anthropic Claude models.
"""

__version__ = "1.0.0"
__author__ = "PranithaVadde"

from .chatbot import SimpleChatbot
from .config import Config

__all__ = ["SimpleChatbot", "Config"]
