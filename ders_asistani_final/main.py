import sys
from PyQt5.QtWidgets import QApplication
from ui.login import Login
from ui.main_ui import MainUI

def open_app(user):
    global win
    win = MainUI(user)
    win.show()

app = QApplication(sys.argv)

with open("assets/style.qss") as f:
    app.setStyleSheet(f.read())

login = Login(open_app)
login.show()

sys.exit(app.exec_())