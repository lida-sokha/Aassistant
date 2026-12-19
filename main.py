
import sys

from PySide6.QtWidgets import QApplication
from app.ui.floating_window import FloatingWindow


def main():
    app = QApplication(sys.argv)

    app.setApplicationName("Screenshot AI Assistant")

    window = FloatingWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
