from PyQt5.QtWidgets import *
import json, os

USERS = "users.json"

def load_users():
    if os.path.exists(USERS):
        with open(USERS, "r") as f:
            return json.load(f)
    return {}

def save_users(data):
    with open(USERS, "w") as f:
        json.dump(data, f)

class Login(QWidget):
    def __init__(self, open_app):
        super().__init__()
        self.open_app = open_app

        self.setWindowTitle("Giriş")
        self.resize(300,200)

        layout = QVBoxLayout()

        self.u = QLineEdit()
        self.u.setPlaceholderText("Kullanıcı adı")

        self.p = QLineEdit()
        self.p.setPlaceholderText("Şifre")
        self.p.setEchoMode(QLineEdit.Password)

        btn = QPushButton("Giriş / Kayıt")
        btn.clicked.connect(self.login)

        layout.addWidget(self.u)
        layout.addWidget(self.p)
        layout.addWidget(btn)

        self.setLayout(layout)

    def login(self):
        users = load_users()
        u, p = self.u.text(), self.p.text()

        if u in users and users[u] != p:
            QMessageBox.warning(self, "Hata", "Şifre yanlış")
            return

        users[u] = p
        save_users(users)

        self.open_app(u)
        self.close()