"""Точка входа настольного приложения CyberGeek."""

import ctypes
import sys

from PyQt5.QtCore import Qt
from PyQt5.QtGui import QIcon
from PyQt5.QtWidgets import QApplication

from src.constants import APP_NAME, APP_VERSION
from src.database import DatabaseManager
from src.main_window import MainWindow
from src.media_manager import MediaManager
from src.paths import get_database_path, get_resource_path


def _configure_windows_taskbar_icon() -> None:
    """Настраивает AppUserModelID в Windows для корректной иконки на панели задач."""
    if sys.platform != "win32":
        return
    try:
        app_id = f"cybergeek.backlog.tracker.{APP_VERSION}"
        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(app_id)
    except Exception:
        pass


def _load_stylesheet(app: QApplication) -> None:
    """Загружает и применяет QSS-таблицу стилей Cyberpunk: Edgerunners."""
    qss_path = get_resource_path("assets", "styles.qss")
    if qss_path.exists():
        app.setStyleSheet(qss_path.read_text(encoding="utf-8"))


def _load_app_icon() -> QIcon:
    """Загружает иконку приложения из папки assets/."""
    ico_path = get_resource_path("assets", "icon.ico")
    if ico_path.exists():
        return QIcon(str(ico_path))
    png_path = get_resource_path("assets", "icon.png")
    if png_path.exists():
        return QIcon(str(png_path))
    return QIcon()


def main() -> int:
    """Инициализирует приложение, БД, медиа-менеджер и запускает цикл Qt."""
    _configure_windows_taskbar_icon()
    QApplication.setAttribute(Qt.AA_EnableHighDpiScaling, True)
    QApplication.setAttribute(Qt.AA_UseHighDpiPixmaps, True)

    app = QApplication(sys.argv)
    app.setApplicationName(APP_NAME)
    app.setApplicationVersion(APP_VERSION)

    app_icon = _load_app_icon()
    if not app_icon.isNull():
        app.setWindowIcon(app_icon)

    _load_stylesheet(app)

    db = DatabaseManager(get_database_path())
    media_manager = MediaManager()

    window = MainWindow(db=db, media_manager=media_manager)
    if not app_icon.isNull():
        window.setWindowIcon(app_icon)
    window.show()

    return app.exec_()


if __name__ == "__main__":
    sys.exit(main())
