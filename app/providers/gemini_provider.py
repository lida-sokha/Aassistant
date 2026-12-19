
from pathlib import Path

from google import genai
from google.genai import types

from app.providers.base_provider import BaseAIProvider
from app.config.settings import (
    GEMINI_API_KEY,
    GEMINI_MODEL
)


class GeminiProvider(BaseAIProvider):

    def __init__(self):
        self.client = genai.Client(
            api_key=GEMINI_API_KEY
        )

        self.model = GEMINI_MODEL

    def ask(
        self,
        image_path: Path,
        question: str,
        conversation_history: list = None
    ) -> str:
        """
        Analyze a screenshot and answer the user's question.
        """

        image_path = Path(image_path)

        if not image_path.exists():
            raise FileNotFoundError(
                f"Screenshot not found: {image_path}"
            )

        # Read screenshot bytes
        image_bytes = image_path.read_bytes()

        # Build image input
        image_part = types.Part.from_bytes(
            data=image_bytes,
            mime_type="image/png"
        )

        # Prepare conversation history
        history = conversation_history or []

        history_text = ""

        for message in history:
            role = message.get("role", "user")
            content = message.get("content", "")

            history_text += (
                f"\n{role.capitalize()}: {content}"
            )

        # Build prompt
        prompt = f"""
You are a helpful AI screenshot assistant.

Analyze the screenshot carefully.

Instructions:
- Explain visible content clearly.
- Answer the user's question directly.
- Use simple and understandable language.
- Do not guess information that is not visible.
- If text is unreadable, explain that.

Previous conversation:
{history_text}

Current question:
{question}
"""

        # Send request to Gemini
        response = self.client.models.generate_content(
            model=self.model,
            contents=[
                image_part,
                prompt
            ],
           config=types.GenerateContentConfig(
                max_output_tokens=2048
            )
        )

        if not response.text:
            raise RuntimeError(
                "Gemini returned an empty response."
            )

        return response.text
