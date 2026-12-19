
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QScrollArea,
    QSizePolicy,
)
from PySide6.QtCore import Qt, QTimer


class ChatWidget(QWidget):

    def __init__(self):
        super().__init__()

        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(12, 12, 12, 12)
        self.layout.setSpacing(12)

        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setHorizontalScrollBarPolicy(
            Qt.ScrollBarPolicy.ScrollBarAlwaysOff
        )

        self.message_container = QWidget()

        self.message_layout = QVBoxLayout(
            self.message_container
        )
        self.message_layout.setContentsMargins(4, 4, 4, 4)
        self.message_layout.setSpacing(14)
        self.message_layout.addStretch()

        self.scroll_area.setWidget(self.message_container)

        self.layout.addWidget(self.scroll_area)

        self.show_welcome_message()

    def show_welcome_message(self):
        self.add_message(
            "AI Assistant",
            "Hello! I'm your Screenshot AI Assistant. "
            "Capture your screen and ask me anything "
            "about what you're viewing.",
            is_user=False
        )

    def add_message(self, sender, message, is_user=False):

        message_layout = QVBoxLayout()
        message_layout.setSpacing(5)

        sender_label = QLabel(sender)
        sender_label.setObjectName("MessageSender")

        message_label = QLabel(message)

        if is_user:
            message_label.setObjectName("UserMessage")
        else:
            message_label.setObjectName("AIMessage")

        message_label.setWordWrap(True)
        message_label.setTextInteractionFlags(
            Qt.TextInteractionFlag.TextSelectableByMouse
        )
        message_label.setSizePolicy(
            QSizePolicy.Policy.Preferred,
            QSizePolicy.Policy.Minimum
        )
        message_label.setTextFormat(
            Qt.TextFormat.PlainText
        )

        message_layout.addWidget(sender_label)
        message_layout.addWidget(message_label)

        # Insert before the stretch at the bottom.
        self.message_layout.insertLayout(
            self.message_layout.count() - 1,
            message_layout
        )

        QTimer.singleShot(100, self.scroll_to_bottom)

    def clear_messages(self):
        while self.message_layout.count():
            item = self.message_layout.takeAt(0)

            if item.layout():
                self.clear_layout(item.layout())

            widget = item.widget()

            if widget:
                widget.deleteLater()

        self.message_layout.addStretch()

    def clear_layout(self, layout):
        while layout.count():
            item = layout.takeAt(0)

            if item.layout():
                self.clear_layout(item.layout())

            widget = item.widget()

            if widget:
                widget.deleteLater()

    def scroll_to_bottom(self):
        scrollbar = self.scroll_area.verticalScrollBar()
        scrollbar.setValue(scrollbar.maximum())
