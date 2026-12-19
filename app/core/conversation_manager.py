
from pathlib import Path
from app.providers.gemini_provider import GeminiProvider


class ConversationManager:
    def __init__(self, provider=None):
        self.provider = provider or GeminiProvider()
        self.history = []
        self.current_image = None

    def set_image(self, image_path: Path):
        """Set the screenshot used for the conversation."""
        image_path = Path(image_path)

        if not image_path.exists():
            raise FileNotFoundError(
                f"Screenshot not found: {image_path}"
            )

        self.current_image = image_path

    def ask(self, question: str) -> str:
        """Send a question to Gemini and save conversation history."""

        if self.current_image is None:
            raise ValueError(
                "No screenshot selected. Please set an image first."
            )

        if not question or not question.strip():
            raise ValueError("Question cannot be empty.")

        question = question.strip()

        # Send the current screenshot, question,
        # and previous conversation to Gemini.
        answer = self.provider.ask(
            image_path=self.current_image,
            question=question,
            conversation_history=self.history
        )

        # Save the conversation only after a successful response.
        self.history.append({
            "role": "user",
            "content": question
        })

        self.history.append({
            "role": "assistant",
            "content": answer
        })

        return answer

    def clear_history(self):
        """Clear previous messages."""
        self.history.clear()

    def get_history(self) -> list:
        """Return all conversation messages."""
        return self.history.copy()

    def get_current_image(self):
        """Return the currently selected screenshot."""
        return self.current_image
