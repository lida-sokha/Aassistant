APP_STYLE = """
QWidget {
    background-color: #FFFFFF;
    color: #1F2937;
    font-family: 'Segoe UI';
    font-size: 10pt;
}

QMainWindow {
    background-color: #FFFFFF;
}

QWidget#MainContainer {
    background-color: #FFFFFF;
}

QWidget#Header {
    background-color: #F5F6F8;
    border-bottom: 1px solid #E2E5EB;
}

QLabel#AppTitle {
    font-size: 13pt;
    font-weight: bold;
    color: #111318;
}

QLabel#Subtitle {
    font-size: 8pt;
    color: #6B7280;
}

QPushButton {
    background-color: #EEF0F4;
    color: #1F2937;
    border: none;
    border-radius: 8px;
    padding: 9px 14px;
}

QPushButton:hover {
    background-color: #E0E3EA;
}

QPushButton:disabled {
    background-color: #F1F2F5;
    color: #A3A8B3;
}

QPushButton#CaptureButton {
    background-color: #7048E8;
    color: white;
    font-weight: bold;
}

QPushButton#CaptureButton:hover {
    background-color: #815FF0;
}

QPushButton#SendButton {
    background-color: #7048E8;
    color: white;
    font-weight: bold;
    min-width: 75px;
}

QPushButton#SendButton:hover {
    background-color: #815FF0;
}

QPushButton#IconButton {
    background-color: transparent;
    color: #6B7280;
    padding: 5px 9px;
    font-size: 12pt;
}

QPushButton#IconButton:hover {
    background-color: #E8EAF0;
    color: #111318;
}

QScrollArea {
    border: none;
    background-color: transparent;
}

QScrollArea QWidget {
    background-color: transparent;
}

QLineEdit {
    background-color: #F5F6F8;
    border: 1px solid #D5D9E0;
    border-radius: 10px;
    padding: 12px;
    color: #111318;
    selection-background-color: #7048E8;
    selection-color: white;
}

QLineEdit:focus {
    border: 1px solid #815FF0;
    background-color: #FFFFFF;
}

QLabel#StatusLabel {
    color: #6B7280;
    font-size: 8pt;
}

QLabel#UserMessage {
    background-color: #E9E2FC;
    color: #1F1346;
    border-radius: 12px;
    padding: 11px;
}

QLabel#AIMessage {
    background-color: #F1F3F7;
    color: #1F2937;
    border-radius: 12px;
    padding: 11px;
}

QLabel#MessageSender {
    color: #6D45E0;
    font-size: 8pt;
    font-weight: bold;
}

QLabel#ImageStatus {
    color: #6D45E0;
    font-size: 8pt;
}
"""