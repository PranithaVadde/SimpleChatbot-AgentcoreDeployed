"""
CLI entry point for SimpleChatbot.

This module provides the command-line interface for testing the chatbot.
"""

import sys
from .chatbot import SimpleChatbot
from .config import Config


def main() -> None:
    """Main entry point for the CLI application."""
    try:
        # Create chatbot instance
        chatbot = SimpleChatbot()

        # Start interactive chat loop
        chatbot.chat_loop()

    except KeyboardInterrupt:
        print("\n\nGoodbye!")
        sys.exit(0)
    except Exception as e:
        print(f"Error: {str(e)}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
