"""
Structured logging module for CloudWatch integration.

Provides JSON-formatted logging compatible with AWS CloudWatch Logs.
"""

import logging
import json
import traceback
from datetime import datetime
from typing import Any, Dict, Optional


class JsonFormatter(logging.Formatter):
    """Custom JSON formatter for CloudWatch-compatible structured logging."""
    
    def format(self, record: logging.LogRecord) -> str:
        """Format log record as JSON string."""
        return record.getMessage()


class StructuredLogger:
    """
    Structured logger for CloudWatch integration.
    
    Emits logs in JSON format with consistent structure including:
    - timestamp (ISO 8601 format)
    - event_type (request, response, error)
    - request_id (correlation ID)
    - event-specific data
    """
    
    def __init__(self, name: str = "mainagent"):
        """
        Initialize structured logger.
        
        Args:
            name: Logger name
        """
        self.logger = logging.getLogger(name)
        self.logger.setLevel(logging.INFO)
        
        # Remove existing handlers to avoid duplicates
        self.logger.handlers.clear()
        
        # CloudWatch-compatible JSON formatter
        handler = logging.StreamHandler()
        handler.setFormatter(JsonFormatter())
        self.logger.addHandler(handler)
    
    def _log(self, level: int, data: Dict[str, Any]) -> None:
        """
        Internal method to log structured data.
        
        Args:
            level: Logging level
            data: Data to log
        """
        self.logger.log(level, json.dumps(data))
    
    def log_request(
        self,
        request_id: str,
        message: str,
        metadata: Optional[Dict[str, Any]] = None
    ) -> None:
        """
        Log incoming request.
        
        Args:
            request_id: Unique request identifier for correlation
            message: User message
            metadata: Optional request metadata
        """
        self._log(logging.INFO, {
            "timestamp": datetime.utcnow().isoformat(),
            "event_type": "request",
            "request_id": request_id,
            "message": message,
            "metadata": metadata or {}
        })
    
    def log_response(
        self,
        request_id: str,
        response: str,
        latency_ms: float
    ) -> None:
        """
        Log outgoing response.
        
        Args:
            request_id: Unique request identifier for correlation
            response: Agent response text
            latency_ms: Request processing latency in milliseconds
        """
        self._log(logging.INFO, {
            "timestamp": datetime.utcnow().isoformat(),
            "event_type": "response",
            "request_id": request_id,
            "response_length": len(response),
            "latency_ms": latency_ms
        })
    
    def log_error(
        self,
        request_id: str,
        error: Exception,
        stack_trace: Optional[str] = None
    ) -> None:
        """
        Log error with full stack trace.
        
        Args:
            request_id: Unique request identifier for correlation
            error: Exception that occurred
            stack_trace: Optional stack trace string
        """
        if stack_trace is None:
            stack_trace = traceback.format_exc()
        
        self._log(logging.ERROR, {
            "timestamp": datetime.utcnow().isoformat(),
            "event_type": "error",
            "request_id": request_id,
            "error": str(error),
            "error_type": type(error).__name__,
            "stack_trace": stack_trace
        })


# Global logger instance
logger = StructuredLogger()
