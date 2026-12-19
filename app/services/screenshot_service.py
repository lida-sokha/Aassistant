
from pathlib import Path
from datetime import datetime

import pyautogui
from PIL import Image


class ScreenshotService:

    def __init__(self):
        self.screenshot_dir = Path("screenshots")
        self.screenshot_dir.mkdir(
            parents=True,
            exist_ok=True
        )

    def capture(self) -> Path:
        """
        Capture the screen when explicitly requested.
        """

        timestamp = datetime.now().strftime(
            "%Y%m%d_%H%M%S"
        )

        file_path = (
            self.screenshot_dir /
            f"screenshot_{timestamp}.png"
        )

        image = pyautogui.screenshot()

        image.save(file_path)

        return file_path

    def resize(
        self,
        image_path: Path,
        max_width: int = 1600
    ) -> Path:
        """
        Resize an image while preserving its aspect ratio.
        """

        with Image.open(image_path) as image:

            if image.width <= max_width:
                return image_path

            ratio = max_width / image.width

            new_height = int(
                image.height * ratio
            )

            resized = image.resize(
                (max_width, new_height),
                Image.Resampling.LANCZOS
            )

            resized.save(image_path)

        return image_path
