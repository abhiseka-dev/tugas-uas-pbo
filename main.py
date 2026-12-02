from pathlib import Path
import sys
from PyQt5.QtWidgets import QApplication
from windows.login import Login


def load_qss(path: Path) -> str:
    if not path.exists():
        return ""
    return path.read_text(encoding="utf-8")

class WindowManager:
    def __init__(self, app: QApplication, base_dir: Path):
        self.app = app
        self.base_dir = base_dir
        self.login_window = None


    def open_login(self):
        self.app.setStyleSheet(load_qss(self.base_dir / "styles" / "login.qss"))
        self.login_window = Login()
        self.login_window.show()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    base_dir = Path(__file__).resolve().parent

    manager = WindowManager(app, base_dir)
    manager.open_login()
    sys.exit(app.exec_())
