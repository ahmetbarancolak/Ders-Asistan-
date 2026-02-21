from PyQt5.QtWidgets import *
from ui.tasks import Tasks
from ui.pomodoro import Pomodoro
from ui.stats import Stats
from ui.planner import Planner
from ui.settings import Settings

class MainUI(QMainWindow):
    def __init__(self, user):
        super().__init__()
        self.setWindowTitle(f"Ders Asistanı - {user}")
        self.resize(1000,700)

        self.stack = QStackedWidget()

        self.pages = {
            "Görevler": Tasks(user),
            "Pomodoro": Pomodoro(user),
            "İstatistik": Stats(user),
            "Plan": Planner(user),
            "Ayarlar": Settings()
        }

        sidebar = QVBoxLayout()
        for name in self.pages:
            btn = QPushButton(name)
            btn.clicked.connect(lambda _, n=name: self.switch(n))
            sidebar.addWidget(btn)

        mainLayout = QHBoxLayout()
        left = QWidget()
        left.setLayout(sidebar)

        mainLayout.addWidget(left)
        mainLayout.addWidget(self.stack)

        container = QWidget()
        container.setLayout(mainLayout)
        self.setCentralWidget(container)

        for p in self.pages.values():
            self.stack.addWidget(p)

    def switch(self, name):
        self.stack.setCurrentWidget(self.pages[name])