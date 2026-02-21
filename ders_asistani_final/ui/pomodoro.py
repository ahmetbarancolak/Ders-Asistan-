from PyQt5.QtWidgets import *
from PyQt5.QtCore import QTimer
from plyer import notification

class Pomodoro(QWidget):
    def __init__(self, user):
        super().__init__()

        self.timer = QTimer()
        self.timer.timeout.connect(self.tick)
        self.sec = 1500

        layout = QVBoxLayout()

        self.label = QLabel("25:00")
        self.label.setStyleSheet("font-size: 30px")

        self.combo = QComboBox()
        self.combo.addItems(["25", "50"])

        btn = QPushButton("Başlat")
        btn.clicked.connect(self.start)

        layout.addWidget(self.label)
        layout.addWidget(self.combo)
        layout.addWidget(btn)

        self.setLayout(layout)

    def start(self):
        self.sec = int(self.combo.currentText()) * 60
        self.timer.start(1000)

    def tick(self):
        self.sec -= 1
        m = self.sec//60
        s = self.sec%60
        self.label.setText(f"{m}:{s:02d}")

        if self.sec <= 0:
            self.timer.stop()
            notification.notify(
                title="Pomodoro",
                message="Süre bitti!"
            )