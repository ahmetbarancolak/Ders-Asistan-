from PyQt5.QtWidgets import *
import matplotlib.pyplot as plt
import json, os

class Stats(QWidget):
    def __init__(self, user):
        super().__init__()
        self.file = f"data/{user}.json"

        layout = QVBoxLayout()

        btn = QPushButton("Grafik Göster")
        btn.clicked.connect(self.show_graph)

        self.label = QLabel()

        layout.addWidget(self.label)
        layout.addWidget(btn)

        self.setLayout(layout)
        self.update_stats()

    def update_stats(self):
        if os.path.exists(self.file):
            with open(self.file) as f:
                data = json.load(f)
                total = len(data.get("tasks", []))
                self.label.setText(f"Toplam görev: {total}")

    def show_graph(self):
        plt.bar(["Görev"], [5])
        plt.show()