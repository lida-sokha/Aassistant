
from pathlib import Path

from app.core.conversation_manager import ConversationManager


def main():
    manager = ConversationManager()

    # Find the latest screenshot.
    screenshot_dir = Path("screenshots")
    screenshots = list(screenshot_dir.glob("*.png"))

    if not screenshots:
        print("No screenshots found.")
        return

    image_path = max(
        screenshots,
        key=lambda path: path.stat().st_mtime
    )

    manager.set_image(image_path)

    print("Screenshot selected:", image_path)

    # First question
    print("\n========== QUESTION 1 ==========")

    question1 = "Describe this screenshot."

    answer1 = manager.ask(question1)

    print("You:", question1)
    print("AI:", answer1)

    # Second question
    print("\n========== QUESTION 2 ==========")

    question2 = "Which file handles screenshot capturing?"

    answer2 = manager.ask(question2)

    print("You:", question2)
    print("AI:", answer2)

    # Third question
    print("\n========== QUESTION 3 ==========")

    question3 = "Explain how that file works."

    answer3 = manager.ask(question3)

    print("You:", question3)
    print("AI:", answer3)

    # Display history
    print("\n========== CONVERSATION HISTORY ==========")

    for message in manager.get_history():
        print(f"\n{message['role'].upper()}:")
        print(message["content"])

    print("\nTotal messages:", len(manager.get_history()))


if __name__ == "__main__":
    main()
