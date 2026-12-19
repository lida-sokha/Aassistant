
from abc import ABC, abstractmethod
from pathlib import Path


class BaseAIProvider(ABC):

    @abstractmethod
    def ask(
        self,
        image_path: Path,
        question: str,
        conversation_history: list = None
    ) -> str:
        """
        Analyze an image and answer a question.

        Every AI provider must implement this method.
        """
        pass
