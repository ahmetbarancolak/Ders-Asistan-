from PyQt5.QtWidgets import *

class Settings(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()

        self.dark = QCheckBox("Dark Mode")

        layout.addWidget(self.dark)
        self.setLayout(layout)