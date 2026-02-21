from PyQt5.QtWidgets import *

class Planner(QWidget):
    def __init__(self, user):
        super().__init__()

        layout = QVBoxLayout()

        self.text = QTextEdit()
        self.text.setPlaceholderText("Günlük plan yaz...")

        layout.addWidget(self.text)
        self.setLayout(layout)