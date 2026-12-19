
import base64
from pathlib import Path

from openai import OpenAI

from app.providers.base_provider import BaseAIProvider
from app.config.settings import (
    OPENAI_API_KEY,
    OPENAI_MODEL
)


class OpenAIProvider(BaseAIProvider):

    def __init__(self):

        self.client = OpenAI(
            api_key=OPENAI_API_KEY
        )

        self.model = OPENAI_MODEL

    def encode_image(self, image_path: Path) -> str:

        with open(image_path, "rb") as image_file:

            return base64.b64encode(
                image_file.read()
            ).decode("utf-8")

    def ask(
        self,
        image_path: Path,
        question: str,
        conversation_history: list = None
    ) -> str:

        base64_image = self.encode_image(image_path)

        history = conversation_history or []

        response = self.client.responses.create(
            model=self.model,

            instructions=(
                "You are a helpful screenshot assistant. "
                "Analyze the provided screenshot carefully. "
                "Explain visible content clearly. "
                "Do not guess when information is unclear."
            ),

            input=[
                *history,
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "input_text",
                            "text": question
                        },
                        {
                            "type": "input_image",
                            "image_url": (
                                f"data:image/png;base64,{base64_image}"
                            ),
                            "detail": "high"
                        }
                    ]
                }
            ]
        )

        return response.output_text
