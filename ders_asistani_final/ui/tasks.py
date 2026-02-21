from PyQt5.QtWidgets import *
import json, os

class Tasks(QWidget):
    def __init__(self, user):
        super().__init__()
        self.file = f"data/{user}.json"

        self.data = {"tasks":[]}
        self.load()

        layout = QVBoxLayout()

        self.input = QLineEdit()
        self.input.setPlaceholderText("Görev gir...")

        btnAdd = QPushButton("Ekle")
        btnAdd.clicked.connect(self.add)

        self.list = QListWidget()

        btnDel = QPushButton("Sil")
        btnDel.clicked.connect(self.delete)

        layout.addWidget(self.input)
        layout.addWidget(btnAdd)
        layout.addWidget(self.list)
        layout.addWidget(btnDel)

        self.setLayout(layout)
        self.refresh()

    def load(self):
        if os.path.exists(self.file):
            with open(self.file, "r") as f:
                self.data = json.load(f)

    def save(self):
        os.makedirs("data", exist_ok=True)
        with open(self.file, "w") as f:
            json.dump(self.data, f)

    def add(self):
        t = self.input.text()
        if t:
            self.data["tasks"].append({"text": t, "done": False})
            self.save()
            self.refresh()

    def delete(self):
        i = self.list.currentRow()
        if i >= 0:
            del self.data["tasks"][i]
            self.save()
            self.refresh()

    def refresh(self):
        self.list.clear()
        for t in self.data["tasks"]:
            status = "✔ " if t["done"] else ""
            self.list.addItem(status + t["text"])