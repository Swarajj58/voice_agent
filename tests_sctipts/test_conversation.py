
from typing import List, Dict


class Conversation:
    """
    Manages conversation history for the voice assistant.
    """
    MAX_TURNS = 8
    def __init__(self, system_prompt: str):
        if not isinstance(system_prompt, str) or not system_prompt.strip():
            raise ValueError("System prompt must be a non-empty string.")

        self.system_prompt = system_prompt.strip()

        # Initialize conversation with system instructions.
        self.messages: List[Dict[str, str]] = [
            {
                "role": "system",
                "content": self.system_prompt
            }
        ]

    def add_user_message(self, message: str) -> None:
        """Append a user message to conversation history."""

        if not isinstance(message, str) or not message.strip():
            raise ValueError("User message cannot be empty.")

        self.messages.append({
            "role": "user",
            "content": message.strip()
        })

    def add_assistant_response(self, response: str) -> None:
        """Append the assistant response to conversation history."""

        if not isinstance(response, str) or not response.strip():
            raise ValueError("Assistant response cannot be empty.")

        self.messages.append({
            "role": "assistant",
            "content": response.strip()
        })

    def trim_history(self) -> None:
            """Keep only the latest 8 complete conversation turns."""

            conversation_messages = self.messages[1:]

            user_messages = [
                msg for msg in conversation_messages
                if msg["role"] == "user"
            ]

            excess_turns = len(user_messages) - self.MAX_TURNS

            if excess_turns > 0:
                del self.messages[1:1 + (excess_turns * 2)]

    def get_history(self) -> List[Dict[str, str]]:
        """Return the complete conversation history."""

        return self.messages.copy()

    def reset(self) -> None:
        """Reset conversation while preserving system instructions."""

        self.messages = [
            {
                "role": "system",
                "content": self.system_prompt
            }
        ]
