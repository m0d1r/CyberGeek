"""Менеджер обложек и графических ресурсов приложения CyberGeek.

Отвечает за безопасное копирование выбранных пользователем постеров
в локальную папку проекта/сборки и загрузку масштабированных QPixmap.
"""

from pathlib import Path
import shutil
from typing import Tuple
import uuid

from src.constants import SUPPORTED_IMAGE_EXTENSIONS
from src.paths import get_covers_dir, get_resource_path


class MediaManager:
    """Управление локальными обложками игр и ресурсами оформления."""

    def __init__(self) -> None:
        self._covers_dir = get_covers_dir()
        self._default_cover_path = get_resource_path(
            "assets", "default_cover.png"
        )

    @property
    def covers_dir(self) -> Path:
        """Возвращает директорию хранения локальных копий обложек."""
        self._covers_dir.mkdir(parents=True, exist_ok=True)
        return self._covers_dir

    def import_cover(self, source_file_path: str) -> str:
        """Копирует изображение обложки в локальную папку covers/.

        Возвращает только имя файла (относительный идентификатор),
        чтобы путь оставался валидным при переносе проекта или запуске .exe.
        """
        source = Path(source_file_path)
        if not source.exists() or not source.is_file():
            raise FileNotFoundError(
                f"Файл обложки не найден: {source_file_path}"
            )

        ext = source.suffix.lower()
        if ext not in SUPPORTED_IMAGE_EXTENSIONS:
            raise ValueError(
                f"Неподдерживаемый формат изображения: {ext or 'неизвестный'}"
            )

        unique_name = f"cover_{uuid.uuid4().hex[:12]}{ext}"
        destination = self.covers_dir / unique_name
        shutil.copy2(source, destination)
        return unique_name

    def resolve_cover_path(self, cover_filename: str) -> Path:
        """Возвращает путь к файлу обложки или к дефолтной заглушке."""
        if cover_filename:
            candidate = self.covers_dir / cover_filename
            if candidate.exists() and candidate.is_file():
                return candidate
        return self._default_cover_path

    def remove_cover_file(self, cover_filename: str) -> None:
        """Удаляет локальный файл обложки, если он существует."""
        if not cover_filename:
            return
        candidate = self.covers_dir / cover_filename
        if candidate.exists() and candidate.is_file():
            try:
                candidate.unlink()
            except OSError:
                pass

    def load_pixmap(self, cover_filename: str, size: Tuple[int, int]):
        """Загружает и пропорционально масштабирует обложку в QPixmap."""
        from PyQt5.QtCore import Qt
        from PyQt5.QtGui import QPixmap

        image_path = self.resolve_cover_path(cover_filename)
        pixmap = QPixmap(str(image_path))
        if pixmap.isNull():
            pixmap = QPixmap(str(self._default_cover_path))
        if pixmap.isNull():
            return pixmap
        return pixmap.scaled(
            size[0],
            size[1],
            Qt.KeepAspectRatio,
            Qt.SmoothTransformation,
        )
