from pathlib import Path
import sys
from PyQt5.QtWidgets import QApplication
from windows.login import Login


def load_qss(path: Path) -> str:
    """Membaca file stylesheet (.qss); mengembalikan string kosong jika file belum ada."""
    if not path.exists():
        return ""
    return path.read_text(encoding="utf-8")


class WindowManager:
    """Mengelola perpindahan window dan penerapan stylesheet aplikasi secara terpusat."""

    def __init__(self, app: QApplication, base_dir: Path):
        # Menyimpan instance QApplication utama dan path root proyek
        self.app = app
        self.base_dir = base_dir
        self.login_window = None

    def open_login(self):
        """Memuat QSS halaman login lalu menampilkan window Login."""
        self.app.setStyleSheet(load_qss(self.base_dir / "styles" / "login.qss"))
        self.login_window = Login()
        self.login_window.show()


# Titik masuk utama aplikasi saat dijalankan dari root proyek
if __name__ == "__main__":
    app = QApplication(sys.argv)

    # Menentukan direktori root proyek agar path asset/QSS konsisten
    base_dir = Path(__file__).resolve().parent

    # Inisialisasi manager dan buka halaman awal (Login)
    manager = WindowManager(app, base_dir)
    manager.open_login()
    sys.exit(app.exec_())