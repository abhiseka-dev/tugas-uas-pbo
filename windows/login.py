from pathlib import Path
import sys
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
    QApplication,
    QWidget,
    QMainWindow,
    QVBoxLayout,
    QHBoxLayout,
    QGridLayout,
    QLabel,
    QPushButton,
    QLineEdit,
    QMessageBox, 
    QFrame,   
)

def load_qss(path: Path) -> str:
    if not path.exists():
        return ""
    return path.read_text(encoding="utf-8")

class Login(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Login")
        self.resize(400,200)

        layout = QVBoxLayout()

        welcome = QLabel("Selamat Datang.")
        welcome.setObjectName("welcomeLabel")
        welcome.setAlignment(Qt.AlignCenter)

        username_layout = QHBoxLayout()
        username_label = QLabel("Username :")
        username_entry = QLineEdit()
        username_entry.setPlaceholderText("misal 'rico'")
        username_entry.setProperty("role", "input")
        for u in [username_label, username_entry]:
            username_layout.addWidget(u)

        password_layout = QHBoxLayout()
        password_label = QLabel("Password :")
        password_entry = QLineEdit()
        password_entry.setPlaceholderText("misal 'rico1234'")
        password_entry.setProperty("role", "input")
        for u in [password_label, password_entry]:
            password_layout.addWidget(u)

        button_layout = QHBoxLayout()
        register_button = QPushButton("Daftar")
        register_button.setProperty("role", "secondary")
        login_button = QPushButton("Masuk")
        login_button.setProperty("role", "primary")
        for b in [register_button,login_button]:
            button_layout.addWidget(b)

        layout.addWidget(welcome)
        for l in [username_layout, password_layout, button_layout]:
            layout.addLayout(l)
        
        self.setLayout(layout)

if __name__ == "__main__":
    app = QApplication(sys.argv)

    base_dir = Path(__file__).resolve().parent.parent
    qss = load_qss(base_dir/ "styles" / "login.qss")
    if qss:
        app.setStyleSheet(qss)
    window = Login()
    window.show()
    sys.exit(app.exec_())