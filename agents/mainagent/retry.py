"""
Retry logic with exponential backoff for Bedrock API calls.

Implements retry strategies for transient errors like rate limits and timeouts.
"""

import time
import random
from typing import Callable, TypeVar, Any
from .errors import RateLimitError, TimeoutError

T = TypeVar('T')


def call_with_retry(
    func: Callable[..., T],
    max_retries: int = 3,
    *args: Any,
    **kwargs: Any
) -> T:
    """
    Call function with exponential backoff retry logic.
    
    Retries on RateLimitError and TimeoutError with exponential backoff.
    Adds jitter to prevent thundering herd problem.
    
    Args:
        func: Function to call
        max_retries: Maximum number of retry attempts
        *args: Positional arguments for func
        **kwargs: Keyword arguments for func
        
    Returns:
        Result from successful function call
        
    Raises:
        RateLimitError: If rate limit persists after all retries
        TimeoutError: If timeout persists after all retries
        Exception: Any other exception from func
    """
    for attempt in range(max_retries):
        try:
            return func(*args, **kwargs)
            
        except RateLimitError:
            if attempt < max_retries - 1:
                # Exponential backoff with jitter
                wait_time = (2 ** attempt) + random.uniform(0, 1)
                time.sleep(wait_time)
            else:
                # Final attempt failed, re-raise
                raise
                
        except TimeoutError:
            if attempt < max_retries - 1:
                # Exponential backoff without jitter for timeouts
                wait_time = 2 ** attempt
                time.sleep(wait_time)
            else:
                # Final attempt failed, re-raise
                raise
    
    # Should never reach here, but for type safety
    raise RuntimeError("Retry logic error")
