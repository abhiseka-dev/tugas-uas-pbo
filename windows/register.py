from pathlib import Path
import sys
from PyQt5.QtWidgets import QTextEdit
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
        self.resize(400,600)

        layout = QVBoxLayout()
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setSpacing(14)

        daftar = QLabel("Daftar.")
        daftar.setObjectName("daftarLabel")
        daftar.setAlignment(Qt.AlignCenter)

        form_layout = QGridLayout()
        form_layout.setHorizontalSpacing(12)
        form_layout.setVerticalSpacing(12)

        nama_lengkap_label = QLabel("Nama Lengkap :")
        nama_lengkap_entry = QLineEdit()
        nama_lengkap_entry.setPlaceholderText("misal 'Rico Alvayanto'")
        nama_lengkap_entry.setProperty("role", "input")

        nomor_hp_label = QLabel("No. HP :")
        nomor_hp_entry = QLineEdit()
        nomor_hp_entry.setPlaceholderText("misal '08123456789'")
        nomor_hp_entry.setProperty("role", "input")

        alamat_label = QLabel("Alamat Lengkap :")
        alamat_entry = QTextEdit()
        alamat_entry.setPlaceholderText("Jl. Merdeka No. 10, RT 02/RW 04\nKel. Jagalan, Kec. Kota\nKediri")
        alamat_entry.setProperty("role", "input")
        alamat_entry.setFixedHeight(82)

        username_label = QLabel("Username :")
        username_entry = QLineEdit()
        username_entry.setPlaceholderText("misal 'rico'")
        username_entry.setProperty("role", "input")

        password_label = QLabel("Password :")
        password_entry = QLineEdit()
        password_entry.setPlaceholderText("misal 'rico1234'")
        password_entry.setEchoMode(QLineEdit.Password)
        password_entry.setProperty("role", "input")

        konfirmasi_password_label = QLabel("Konfirmasi Password :")
        konfirmasi_password_entry = QLineEdit()
        konfirmasi_password_entry.setPlaceholderText("misal 'rico1234'")
        konfirmasi_password_entry.setEchoMode(QLineEdit.Password)
        konfirmasi_password_entry.setProperty("role", "input")

        rows = [
            (nama_lengkap_label, nama_lengkap_entry),
            (nomor_hp_label, nomor_hp_entry),
            (alamat_label, alamat_entry),
            (username_label, username_entry),
            (password_label, password_entry),
            (konfirmasi_password_label, konfirmasi_password_entry),
        ]

        for row_idx, (lbl, inp) in enumerate(rows):
            form_layout.addWidget(lbl, row_idx, 0)
            form_layout.addWidget(inp, row_idx, 1)

        daftar_button = QPushButton("Daftar")
        daftar_button.setProperty("role", "primary")

        layout.addWidget(daftar)
        layout.addLayout(form_layout)
        layout.addStretch()
        layout.addWidget(daftar_button)

        self.setLayout(layout)
        
if __name__ == "__main__":
    app = QApplication(sys.argv)

    base_dir = Path(__file__).resolve().parent.parent
    qss = load_qss(base_dir/ "styles" / "register.qss")
    if qss:
        app.setStyleSheet(qss)
    window = Login()
    window.show()
    sys.exit(app.exec_())