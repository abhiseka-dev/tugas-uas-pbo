from pathlib import Path
import sys
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
    QApplication,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

# Mendukung import baik saat dijalankan lewat main.py (dari root) maupun langsung dari folder windows/
try:
    from windows.register import Register
except ImportError:
    from register import Register


def load_qss(path: Path) -> str:
    """Membaca file stylesheet (.qss); mengembalikan string kosong jika file belum ada."""
    if not path.exists():
        return ""
    return path.read_text(encoding="utf-8")


class Login(QWidget):
    """Halaman login pengguna."""

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Login")
        self.resize(420, 280)

        # Menyimpan referensi window Register agar tidak terhapus garbage collector saat dibuka
        self.register_window = None

        # Layout utama vertikal pembungkus seluruh komponen halaman
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(24, 24, 24, 24)
        main_layout.setSpacing(16)

        # Label sapaan di bagian atas (ditargetkan lewat objectName di QSS)
        welcome = QLabel("Selamat Datang.")
        welcome.setObjectName("welcomeLabel")
        welcome.setAlignment(Qt.AlignCenter)

        # Grid layout untuk merapikan pasangan label dan input form
        form_layout = QGridLayout()
        form_layout.setHorizontalSpacing(12)
        form_layout.setVerticalSpacing(12)

        # Input Username
        username_label = QLabel("Username :")
        self.username_entry = QLineEdit()
        self.username_entry.setPlaceholderText("misal 'rico'")
        self.username_entry.setProperty("role", "input")

        # Input Password (karakter disembunyikan saat diketik)
        password_label = QLabel("Password :")
        self.password_entry = QLineEdit()
        self.password_entry.setPlaceholderText("misal 'rico1234'")
        self.password_entry.setEchoMode(QLineEdit.Password)
        self.password_entry.setProperty("role", "input")

        # Susun baris form ke grid (baris, kolom)
        form_layout.addWidget(username_label, 0, 0)
        form_layout.addWidget(self.username_entry, 0, 1)
        form_layout.addWidget(password_label, 1, 0)
        form_layout.addWidget(self.password_entry, 1, 1)

        # Layout horizontal untuk tombol aksi (Daftar & Masuk)
        button_layout = QHBoxLayout()
        button_layout.setSpacing(10)

        # Tombol pindah ke halaman Registrasi
        self.register_button = QPushButton("Daftar")
        self.register_button.setProperty("role", "secondary")
        self.register_button.clicked.connect(self.register_button_func)

        # Tombol submit Login (belum dihubungkan ke autentikasi database)
        self.login_button = QPushButton("Masuk")
        self.login_button.setProperty("role", "primary")
        self.login_button.clicked.connect(self.login_button_func)

        button_layout.addWidget(self.register_button)
        button_layout.addWidget(self.login_button)

        # Gabungkan seluruh layout ke layout utama
        main_layout.addWidget(welcome)
        main_layout.addLayout(form_layout)
        main_layout.addStretch()
        main_layout.addLayout(button_layout)

        self.setLayout(main_layout)

    def register_button_func(self):
        """Membuka halaman Register lalu menutup halaman Login saat ini."""
        self.register_window = Register()
        self.register_window.show()
        self.close()

    def login_button_func(self):
        """Placeholder untuk validasi login ke database."""
        pass


# Blok pengujian mandiri saat login.py dijalankan langsung
if __name__ == "__main__":
    app = QApplication(sys.argv)

    # Ambil path relatif ke styles/login.qss dari direktori root proyek
    base_dir = Path(__file__).resolve().parent.parent
    qss = load_qss(base_dir / "styles" / "login.qss")
    if qss:
        app.setStyleSheet(qss)

    window = Login()
    window.show()
    sys.exit(app.exec_())