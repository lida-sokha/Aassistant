
from PySide6.QtCore import (
    Qt,
    QThread,
    Signal,
    QTimer,
    QObject,
)

from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QLineEdit,
    QMessageBox,
    QFrame,
)

from app.core.keyboard_manager import KeyboardManager
from app.services.screenshot_service import ScreenshotService
from app.core.conversation_manager import ConversationManager
from app.ui.chat_widget import ChatWidget
from app.ui.styles import APP_STYLE


# ==========================================
# AI WORKER
# ==========================================

class AIWorker(QThread):

    finished_signal = Signal(str)
    error_signal = Signal(str)

    def __init__(self, manager, question):
        super().__init__()

        self.manager = manager
        self.question = question

    def run(self):
        try:
            answer = self.manager.ask(self.question)
            self.finished_signal.emit(answer)

        except Exception as error:
            self.error_signal.emit(str(error))


# ==========================================
# KEYBOARD SIGNALS
# ==========================================

class ShortcutSignals(QObject):

    screenshot_requested = Signal()
    hide_requested = Signal()
    show_requested = Signal()


# ==========================================
# FLOATING WINDOW
# ==========================================

class FloatingWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        # Services
        self.screenshot_service = ScreenshotService()
        self.conversation_manager = ConversationManager()

        self.worker = None
        self.is_processing = False

        # Window configuration
        self.setWindowTitle("Screenshot AI Assistant")

        self.setWindowFlags(
            Qt.WindowType.Tool
            | Qt.WindowType.WindowStaysOnTopHint
            | Qt.WindowType.FramelessWindowHint
        )

       # Smaller floating widget
        self.resize(280, 380)
        self.setMinimumSize(260, 320)

        # Position on the right side of the screen
        screen = self.screen().availableGeometry()

        x = screen.right() - self.width() - 20
        y = screen.top() + 150

        self.move(x, y)

        self.setStyleSheet(APP_STYLE)

        # Build UI
        self.setup_ui()

        # Keyboard shortcuts
        self.shortcut_signals = ShortcutSignals()

        self.shortcut_signals.screenshot_requested.connect(
            self.capture_from_shortcut
        )

        self.shortcut_signals.hide_requested.connect(
            self.hide_assistant
        )

        self.shortcut_signals.show_requested.connect(
            self.show_assistant
        )

        self.keyboard_manager = KeyboardManager(
            self.shortcut_signals.screenshot_requested.emit,
            self.shortcut_signals.hide_requested.emit,
            self.shortcut_signals.show_requested.emit
        )

        self.keyboard_manager.start()

    # ======================================
    # UI SETUP
    # ======================================

    def setup_ui(self):

        main_container = QWidget()
        main_container.setObjectName("MainContainer")

        self.setCentralWidget(main_container)

        main_layout = QVBoxLayout(main_container)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # Header
        header = self.create_header()
        main_layout.addWidget(header)

        # Chat area
        self.chat_widget = ChatWidget()
        main_layout.addWidget(self.chat_widget, 1)

        # Screenshot status
        self.image_status = QLabel(
            "No screenshot captured"
        )

        self.image_status.setObjectName("ImageStatus")
        self.image_status.setContentsMargins(16, 5, 16, 5)

        main_layout.addWidget(self.image_status)

        # Input area
        input_area = self.create_input_area()
        main_layout.addWidget(input_area)

        # Status only — no screenshot button
        self.status_label = QLabel("Ready")
        self.status_label.setObjectName("StatusLabel")
        self.status_label.setContentsMargins(12, 5, 12, 8)

        main_layout.addWidget(self.status_label)

    # ======================================
    # HEADER
    # ======================================

    def create_header(self):

        header = QFrame()
        header.setObjectName("Header")

        layout = QHBoxLayout(header)
        layout.setContentsMargins(16, 12, 12, 12)

        title_layout = QVBoxLayout()
        title_layout.setSpacing(3)

        title = QLabel("✦ Screenshot AI")
        title.setObjectName("AppTitle")

        subtitle = QLabel(
            "Your intelligent screen assistant"
        )
        subtitle.setObjectName("Subtitle")

        title_layout.addWidget(title)
        title_layout.addWidget(subtitle)

        layout.addLayout(title_layout)
        layout.addStretch()

        # New Chat
        clear_button = QPushButton("New Chat")
        clear_button.setObjectName("IconButton")
        clear_button.clicked.connect(self.new_chat)

        # Minimize
        minimize_button = QPushButton("−")
        minimize_button.setObjectName("IconButton")
        minimize_button.clicked.connect(self.showMinimized)

        # Close
        close_button = QPushButton("×")
        close_button.setObjectName("IconButton")
        close_button.clicked.connect(self.close)

        layout.addWidget(clear_button)
        layout.addWidget(minimize_button)
        layout.addWidget(close_button)

        return header

    # ======================================
    # INPUT AREA
    # ======================================

    def create_input_area(self):

        container = QWidget()

        layout = QHBoxLayout(container)
        layout.setContentsMargins(12, 10, 12, 10)
        layout.setSpacing(8)

        self.question_input = QLineEdit()

        self.question_input.setPlaceholderText(
            "Ask a follow-up question..."
        )

        self.question_input.returnPressed.connect(
            self.send_question
        )

        self.send_button = QPushButton("Send")
        self.send_button.setObjectName("SendButton")

        self.send_button.clicked.connect(
            self.send_question
        )

        layout.addWidget(self.question_input, 1)
        layout.addWidget(self.send_button)

        return container
    # ======================================
    # SCREENSHOT
    # ======================================

    def capture_screenshot(self):

        if self.is_processing:
            return

        try:
            image_path = self.screenshot_service.capture()

            self.conversation_manager.set_image(image_path)
            self.conversation_manager.clear_history()

            self.chat_widget.clear_messages()

            self.image_status.setText(
                f"Screenshot: {image_path.name}"
            )

            self.chat_widget.add_message(
                "AI Assistant",
                "Screenshot captured. Analyzing your screen..."
            )

            self.status_label.setText("Analyzing...")

           
            default_question = """
                You are an AI assistant. Carefully analyze the screenshot and follow
                the instructions below based on its content.

                1. MULTIPLE-CHOICE QUESTIONS:
                - Read the question and all available answer choices carefully.
                - Select the correct answer.
                - If there are multiple questions, answer all of them.
                - Give only the answer and its corresponding option letter.
                - Do not provide explanations or additional information.

                Example:
                1. B
                2. A
                3. D

                2. WRITTEN QUESTIONS / THEORY:
                - Read the question carefully.
                - Answer exactly what the question asks.
                - Base your answer on the information and requirements provided.
                - Be accurate, clear, and concise.
                - Do not add unrelated information.
                - If there are multiple questions, answer each separately.

                3. PROGRAMMING EXERCISES WITH TODO:

                - Read the complete exercise instructions and understand
                    the existing code before writing anything.

                - Identify every TODO section that needs to be completed.

                - Understand the purpose of each TODO and how it connects
                    to the rest of the existing program.

                - Write the simplest correct solution that satisfies
                    all exercise requirements.

                - PRIORITIZE:
                    * Simple and readable logic.
                    * Beginner-friendly programming techniques.
                    * Clear variable names.
                    * Straightforward conditions and loops.
                    * Basic built-in functions and standard libraries.
                    * Code that is easy to understand and explain.

                - AVOID:
                    * Unnecessarily complicated algorithms.
                    * Advanced programming techniques unless required.
                    * Unnecessary classes, functions, or abstractions.
                    * Complex one-line expressions.
                    * Unnecessary libraries or dependencies.
                    * Overengineering the solution.

                - Use the programming concepts demonstrated in the
                    existing code or exercise whenever possible.

                - Do not introduce advanced concepts when a simpler
                    approach can solve the same problem.

                - Provide ONLY the code that belongs inside the TODO sections.

                - Do not rewrite existing code outside TODO sections.

                - Do not repeat imports, functions, classes, or code
                    that are already provided.

                - Preserve the original programming language,
                    variable names, function names, and code structure.

                - If there are multiple TODO sections, complete each
                    one in the original order.

                - Make sure the code works with the existing program
                    and satisfies the expected input/output format.

                - Do not include explanations unless the exercise
                    explicitly asks for explanations.

                - Before returning the answer, mentally verify that
                    the solution is correct, readable, and not unnecessarily
                    complicated.

                MOST IMPORTANT:
                Choose the simplest correct solution that a beginner
                learning the programming language could understand.
                Do not use advanced logic just to make the solution
                shorter or more impressive.


                4. PROGRAMMING EXERCISES WITHOUT TODO:
                - Read all instructions carefully.
                - Identify the requirements and expected output.
                - Provide a complete working code solution.
                - Include necessary imports and the complete implementation.
                - Follow the required input/output format.
                - Keep the solution consistent with the requested programming language.

                5. EXISTING CODE / ERROR MESSAGES:
                - Identify the problem or error.
                - Provide the corrected code for the relevant section.
                - If the screenshot contains a TODO, follow section 3 instead.
                - Avoid rewriting unrelated code.


                IMPORTANT RESPONSE RULES:
                - Prioritize the exact instructions shown in the screenshot.
                - Identify whether the content is multiple-choice, a written question,
                or a programming exercise before answering.
                - For multiple-choice questions, output only the answers.
                - For written questions, answer directly.
                - For TODO exercises, output only the code to insert into TODO sections.
                - Use Markdown code blocks when providing code.
                - Never invent missing requirements.
                - If text is unclear or cut off, state what cannot be read.
                - If multiple types of questions appear together, answer each
                according to its corresponding section.
                """


            self.start_ai_request(default_question)

        except Exception as error:

            self.set_processing(False)

            QMessageBox.critical(
                self,
                "Screenshot Error",
                str(error)
            )

    # ======================================
    # SCREENSHOT SHORTCUT
    # ======================================

    def capture_from_shortcut(self):
        if self.is_processing:
            return

        self.hide()

        QTimer.singleShot(
            500,
            self.capture_and_restore
        )

    def capture_and_restore(self):

        try:
            self.capture_screenshot()

        finally:
            self.show()
            self.raise_()
            self.activateWindow()

    # ======================================
    # HIDE AND SHOW SHORTCUTS
    # ======================================

    def hide_assistant(self):

        if self.is_processing:
            return

        self.hide()

    def show_assistant(self):

        self.showNormal()
        self.raise_()
        self.activateWindow()

    # ======================================
    # AI REQUEST
    # ======================================

    def start_ai_request(self, question):

        if self.is_processing:
            return

        self.set_processing(True)

        self.worker = AIWorker(
            self.conversation_manager,
            question
        )

        self.worker.finished_signal.connect(
            self.handle_ai_response
        )

        self.worker.error_signal.connect(
            self.handle_ai_error
        )

        self.worker.finished.connect(
            self.cleanup_worker
        )

        self.worker.start()

    # ======================================
    # FOLLOW-UP QUESTIONS
    # ======================================

    def send_question(self):

        if self.is_processing:
            return

        question = self.question_input.text().strip()

        if not question:
            return

        if self.conversation_manager.get_current_image() is None:

            QMessageBox.information(
                self,
                "Screenshot Required",
                "Please capture a screenshot first."
            )

            return

        self.chat_widget.add_message(
            "You",
            question,
            is_user=True
        )

        self.question_input.clear()

        self.status_label.setText("Thinking...")

        self.start_ai_request(question)

    # ======================================
    # AI RESPONSE
    # ======================================

    def handle_ai_response(self, answer):

        self.chat_widget.add_message(
            "AI Assistant",
            answer,
            is_user=False
        )

        self.status_label.setText("Ready")

    def handle_ai_error(self, error):

        self.chat_widget.add_message(
            "AI Assistant",
            f"Sorry, something went wrong:\n{error}",
            is_user=False
        )

        self.status_label.setText("Error")

    def cleanup_worker(self):

        worker = self.sender()

        self.worker = None

        self.set_processing(False)

        if worker:
            worker.deleteLater()

    # ======================================
    # PROCESSING STATE
    # ======================================

    def set_processing(self, processing):
        self.is_processing = processing

        # Disable input while AI is processing
        self.send_button.setDisabled(processing)
        self.question_input.setDisabled(processing)

        # Update button text
        self.send_button.setText(
            "..." if processing else "Send"
        )

        # Update status
        self.status_label.setText(
            "Analyzing..." if processing else "Ready"
        )

    # ======================================
    # NEW CHAT
    # ======================================

    def new_chat(self):

        if self.is_processing:
            return

        self.conversation_manager.clear_history()

        self.chat_widget.clear_messages()
        self.chat_widget.show_welcome_message()

        self.image_status.setText(
            "No screenshot captured"
        )

        self.status_label.setText(
            "New conversation"
        )

    # ======================================
    # CLOSE APPLICATION
    # ======================================

    def closeEvent(self, event):

        if self.worker and self.worker.isRunning():

            QMessageBox.information(
                self,
                "Please wait",
                "Please wait for the AI response to finish before closing."
            )

            event.ignore()
            return

        self.keyboard_manager.stop()

        event.accept()
