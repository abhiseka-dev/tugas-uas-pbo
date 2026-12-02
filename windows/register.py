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
    """Membaca file stylesheet (.qss); mengembalikan string kosong jika file tidak ada."""
    if not path.exists():
        return ""
    return path.read_text(encoding="utf-8")


class Register(QWidget):
    """Halaman registrasi akun pengguna baru."""

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Login")
        self.resize(400, 600)

        # Layout utama vertikal pembungkus seluruh elemen halaman
        layout = QVBoxLayout()
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setSpacing(14)

        # Label judul halaman (ditargetkan oleh objectName di QSS)
        self.daftar = QLabel("Daftar.")
        self.daftar.setObjectName("daftarLabel")
        self.daftar.setAlignment(Qt.AlignCenter)

        # Grid layout untuk menyusun pasangan label (kolom 0) dan input (kolom 1) agar sejajar
        form_container = QGridLayout()

        # Field Nama Lengkap
        self.nama_lengkap_label = QLabel("Nama Lengkap :")
        self.nama_lengkap_entry = QLineEdit()
        self.nama_lengkap_entry.setPlaceholderText("misal 'Rico Alvayanto'")
        self.nama_lengkap_entry.setProperty("role", "input")

        # Field Nomor HP
        self.nomor_hp_label = QLabel("No. HP :")
        self.nomor_hp_entry = QLineEdit()
        self.nomor_hp_entry.setPlaceholderText("misal '08123456789'")
        self.nomor_hp_entry.setProperty("role", "input")

        # Field Alamat Lengkap (multi-baris dengan tinggi tetap)
        self.alamat_label = QLabel("Alamat Lengkap :")
        self.alamat_entry = QTextEdit()
        self.alamat_entry.setPlaceholderText("Jl. Merdeka No. 10, RT 02/RW 04\nKel. Jagalan, Kec. Kota\nKediri")
        self.alamat_entry.setProperty("role", "input")
        self.alamat_entry.setFixedHeight(82)

        # Field Username
        self.username_label = QLabel("Username :")
        self.username_entry = QLineEdit()
        self.username_entry.setPlaceholderText("misal 'rico'")
        self.username_entry.setProperty("role", "input")

        # Field Password (disembunyikan karakternya saat diketik)
        self.password_label = QLabel("Password :")
        self.password_entry = QLineEdit()
        self.password_entry.setPlaceholderText("misal 'rico1234'")
        self.password_entry.setEchoMode(QLineEdit.Password)
        self.password_entry.setProperty("role", "input")

        # Field Konfirmasi Password
        self.konfirmasi_password_label = QLabel("Konfirmasi Password :")
        self.konfirmasi_password_entry = QLineEdit()
        self.konfirmasi_password_entry.setPlaceholderText("misal 'rico1234'")
        self.konfirmasi_password_entry.setEchoMode(QLineEdit.Password)
        self.konfirmasi_password_entry.setProperty("role", "input")

        # Tombol submit pendaftaran (belum dihubungkan ke fungsi simpan/database)
        self.daftar_button = QPushButton("Daftar")
        self.daftar_button.setProperty("role", "primary")

        # Daftar pasangan (label, input) berurutan sesuai baris form
        rows = [
            (self.nama_lengkap_label, self.nama_lengkap_entry),
            (self.nomor_hp_label, self.nomor_hp_entry),
            (self.alamat_label, self.alamat_entry),
            (self.username_label, self.username_entry),
            (self.password_label, self.password_entry),
            (self.konfirmasi_password_label, self.konfirmasi_password_entry),
        ]

        # Masukkan setiap pasangan ke grid berdasarkan nomor baris (row_id)
        for row_id, (label, input) in enumerate(rows):
            form_container.addWidget(label, row_id, 0)
            form_container.addWidget(input, row_id, 1)

        # Susun grid form, spacer fleksibel, dan tombol daftar ke layout utama
        layout.addLayout(form_container)
        layout.addStretch()
        layout.addWidget(self.daftar_button)

        self.setLayout(layout)


# Blok pengujian mandiri saat file register.py dijalankan langsung
if __name__ == "__main__":
    app = QApplication(sys.argv)

    # Resolusi path relatif ke folder styles/register.qss dari root proyek
    base_dir = Path(__file__).resolve().parent.parent
    qss = load_qss(base_dir / "styles" / "register.qss")
    if qss:
        app.setStyleSheet(qss)

    window = Register()
    window.show()
    sys.exit(app.exec_())