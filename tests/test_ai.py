from pathlib import Path
from app.providers.gemini_provider import GeminiProvider


def main():
    provider = GeminiProvider()

    screenshot_dir = Path("screenshots")
    screenshots = list(screenshot_dir.glob("*.png"))

    if not screenshots:
        print("No screenshots found. Please capture a screenshot first.")
        return

    # Select the most recently created screenshot
    image_path = max(screenshots, key=lambda path: path.stat().st_mtime)

    print("Using screenshot:", image_path)

    question = "Describe what you can see in this screenshot."

    answer = provider.ask(
        image_path=image_path,
        question=question
    )

    print("\n========== GEMINI RESPONSE ==========")
    print(answer)
    print("=====================================")


if __name__ == "__main__":
    main()