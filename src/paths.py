"""Управление путями к ресурсам и пользовательским данным.

Обеспечивает корректную работу как при запуске из исходного кода,
так и при запуске собранного standalone-файла PyInstaller (.exe).
"""

from pathlib import Path
import sys

from src.constants import (
    COVERS_DIRNAME,
    DATA_DIRNAME_DEV,
    DATA_DIRNAME_FROZEN,
    DATABASE_FILENAME,
)


def is_frozen() -> bool:
    """Возвращает True, если приложение запущено из сборки PyInstaller."""
    return bool(getattr(sys, "frozen", False))


def get_project_root() -> Path:
    """Возвращает корневую директорию проекта или временный каталог PyInstaller."""
    if is_frozen():
        meipass = getattr(sys, "_MEIPASS", None)
        if meipass:
            return Path(meipass)
        return Path(sys.executable).resolve().parent
    return Path(__file__).resolve().parent.parent


def get_resource_path(*relative_parts: str) -> Path:
    """Возвращает абсолютный путь к встроенному ресурсу (assets, qss, иконки)."""
    return get_project_root().joinpath(*relative_parts)


def get_data_dir() -> Path:
    """Возвращает каталог для хранения БД и пользовательских обложек.

    В режиме .exe создаёт папку рядом с исполняемым файлом,
    чтобы данные сохранялись между запусками.
    """
    if is_frozen():
        base_dir = Path(sys.executable).resolve().parent / DATA_DIRNAME_FROZEN
    else:
        base_dir = get_project_root() / DATA_DIRNAME_DEV
    base_dir.mkdir(parents=True, exist_ok=True)
    return base_dir


def get_database_path() -> Path:
    """Возвращает путь к файлу базы данных SQLite."""
    return get_data_dir() / DATABASE_FILENAME


def get_covers_dir() -> Path:
    """Возвращает путь к локальной папке для скопированных обложек игр."""
    covers_dir = get_data_dir() / COVERS_DIRNAME
    covers_dir.mkdir(parents=True, exist_ok=True)
    return covers_dir
