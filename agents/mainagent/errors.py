"""
Custom error classes for Mainagent.

Defines error types with appropriate HTTP status codes for AgentCore Runtime.
"""

from typing import Dict, Any


class AgentError(Exception):
    """
    Base class for agent errors.
    
    Provides methods to convert errors to JSON and HTTP status codes.
    """
    
    def __init__(self, code: str, message: str, details: str = ""):
        """
        Initialize agent error.
        
        Args:
            code: Error code (e.g., "INVALID_REQUEST")
            message: Human-readable error message
            details: Additional error context
        """
        self.code = code
        self.message = message
        self.details = details
        super().__init__(message)
    
    def to_json(self) -> Dict[str, Any]:
        """
        Convert error to JSON format.
        
        Returns:
            dict: Error in JSON format
        """
        return {
            "error": {
                "code": self.code,
                "message": self.message,
                "details": self.details
            }
        }
    
    def to_http_status(self) -> int:
        """
        Map error code to HTTP status.
        
        Returns:
            int: HTTP status code
        """
        error_status_map = {
            "INVALID_REQUEST": 400,
            "UNAUTHORIZED": 401,
            "RATE_LIMIT": 429,
            "TIMEOUT": 504,
            "BEDROCK_ERROR": 502,
            "INTERNAL_ERROR": 500,
            "SERVICE_UNAVAILABLE": 503
        }
        return error_status_map.get(self.code, 500)


class ValidationError(AgentError):
    """Error for invalid client requests (400)."""
    
    def __init__(self, message: str, details: str = ""):
        """
        Initialize validation error.
        
        Args:
            message: Error message
            details: Additional details
        """
        super().__init__("INVALID_REQUEST", message, details)


class TimeoutError(AgentError):
    """Error for request timeouts (504)."""
    
    def __init__(self, message: str = "Request processing timed out", details: str = ""):
        """
        Initialize timeout error.
        
        Args:
            message: Error message
            details: Additional details
        """
        super().__init__("TIMEOUT", message, details)


class RateLimitError(AgentError):
    """Error for rate limiting (429)."""
    
    def __init__(self, message: str = "Rate limit exceeded, retry later", details: str = ""):
        """
        Initialize rate limit error.
        
        Args:
            message: Error message
            details: Additional details
        """
        super().__init__("RATE_LIMIT", message, details)


class BedrockAPIError(AgentError):
    """Error for Bedrock API failures (502)."""
    
    def __init__(self, message: str, details: str = ""):
        """
        Initialize Bedrock API error.
        
        Args:
            message: Error message
            details: Additional details
        """
        super().__init__("BEDROCK_ERROR", message, details)
