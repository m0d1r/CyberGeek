"""Диалоговое окно добавления и редактирования карточки игры."""

from pathlib import Path
from typing import List, Optional

from PyQt5.QtCore import Qt
from PyQt5.QtGui import QKeyEvent
from PyQt5.QtWidgets import QDialog, QFileDialog, QMessageBox

from src.constants import (
    DEFAULT_GENRES,
    DIALOG_COVER_SIZE,
    GAME_STATUSES,
    IMAGE_FILE_FILTER,
)
from src.media_manager import MediaManager
from src.models import Game, Platform
from ui.ui_game_dialog import Ui_GameDialog


class GameDialog(QDialog):
    """Форма создания новой игры или редактирования существующей записи."""

    def __init__(
        self,
        platforms: List[Platform],
        media_manager: MediaManager,
        game: Optional[Game] = None,
        parent=None,
    ) -> None:
        super().__init__(parent)
        self.ui = Ui_GameDialog()
        self.ui.setupUi(self)

        self._platforms = platforms
        self._media = media_manager
        self._existing_game = game
        self._selected_source_cover: Optional[str] = None
        self._current_cover_filename: str = game.cover_path if game else ""
        self._clear_cover_requested: bool = False

        self._populate_combos()
        self._connect_signals()

        if game is not None:
            self._load_game_data(game)
        else:
            self._update_cover_preview("")

    def _populate_combos(self) -> None:
        """Заполняет выпадающие списки жанров, платформ и статусов."""
        self.ui.genreComboBox.addItems(DEFAULT_GENRES)
        self.ui.statusComboBox.addItems(GAME_STATUSES)

        self.ui.platformComboBox.clear()
        for platform in self._platforms:
            self.ui.platformComboBox.addItem(platform.name, platform.id)

    def _connect_signals(self) -> None:
        """Подключает сигналы кнопок диалога."""
        self.ui.selectCoverButton.clicked.connect(self._choose_cover_file)
        self.ui.clearCoverButton.clicked.connect(self._clear_cover)
        self.ui.primaryButton.clicked.connect(self._on_save_clicked)
        self.ui.cancelButton.clicked.connect(self.reject)

    def _load_game_data(self, game: Game) -> None:
        """Заполняет поля формы данными редактируемой игры."""
        self.setWindowTitle(f"Редактирование — {game.title}")
        self.ui.dialogTitleLabel.setText("РЕДАКТИРОВАНИЕ КАРТОЧКИ ИГРЫ")

        self.ui.titleLineEdit.setText(game.title)
        self.ui.genreComboBox.setCurrentText(game.genre)

        platform_idx = self.ui.platformComboBox.findData(game.platform_id)
        if platform_idx >= 0:
            self.ui.platformComboBox.setCurrentIndex(platform_idx)

        status_idx = self.ui.statusComboBox.findText(game.status)
        if status_idx >= 0:
            self.ui.statusComboBox.setCurrentIndex(status_idx)

        self.ui.ratingSpinBox.setValue(game.rating)
        self.ui.hoursSpinBox.setValue(game.hours_played)
        self.ui.yearSpinBox.setValue(game.release_year)

        self._update_cover_preview(game.cover_path)

    def _update_cover_preview(
        self, cover_filename: str, raw_file_path: Optional[str] = None
    ) -> None:
        """Обновляет предпросмотр постера внутри диалога."""
        if raw_file_path:
            from PyQt5.QtGui import QPixmap

            pixmap = QPixmap(raw_file_path)
            if not pixmap.isNull():
                scaled = pixmap.scaled(
                    DIALOG_COVER_SIZE[0],
                    DIALOG_COVER_SIZE[1],
                    Qt.KeepAspectRatio,
                    Qt.SmoothTransformation,
                )
                self.ui.coverPreviewLabel.setPixmap(scaled)
                self.ui.coverFileLabel.setText(Path(raw_file_path).name)
                return

        pixmap = self._media.load_pixmap(cover_filename, DIALOG_COVER_SIZE)
        self.ui.coverPreviewLabel.setPixmap(pixmap)
        if cover_filename:
            self.ui.coverFileLabel.setText(cover_filename)
        else:
            self.ui.coverFileLabel.setText("Используется стандартная обложка")

    def _choose_cover_file(self) -> None:
        """Открывает стандартный диалог выбора изображения обложки."""
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Выберите обложку или постер игры",
            "",
            IMAGE_FILE_FILTER,
        )
        if not file_path:
            return
        self._selected_source_cover = file_path
        self._clear_cover_requested = False
        self._update_cover_preview("", raw_file_path=file_path)

    def _clear_cover(self) -> None:
        """Сбрасывает обложку игры на стандартную заглушку."""
        self._selected_source_cover = None
        self._clear_cover_requested = True
        self._update_cover_preview("")

    def _on_save_clicked(self) -> None:
        """Проверяет корректность введённых данных перед сохранением."""
        title = self.ui.titleLineEdit.text().strip()
        genre = self.ui.genreComboBox.currentText().strip()

        if not title:
            QMessageBox.warning(
                self,
                "Проверка данных",
                "Пожалуйста, введите название игры.",
            )
            self.ui.titleLineEdit.setFocus()
            return

        if not genre:
            QMessageBox.warning(
                self,
                "Проверка данных",
                "Пожалуйста, укажите жанр игры.",
            )
            self.ui.genreComboBox.setFocus()
            return

        if self.ui.platformComboBox.currentData() is None:
            QMessageBox.warning(
                self,
                "Проверка данных",
                "Не выбрана игровая платформа.",
            )
            return

        self.accept()

    def build_game(self) -> Game:
        """Формирует итоговую модель Game и при необходимости копирует обложку."""
        final_cover = self._current_cover_filename

        if self._clear_cover_requested:
            final_cover = ""
        elif self._selected_source_cover:
            final_cover = self._media.import_cover(self._selected_source_cover)

        return Game(
            id=self._existing_game.id if self._existing_game else None,
            title=self.ui.titleLineEdit.text().strip(),
            genre=self.ui.genreComboBox.currentText().strip(),
            platform_id=int(self.ui.platformComboBox.currentData()),
            status=self.ui.statusComboBox.currentText(),
            rating=round(float(self.ui.ratingSpinBox.value()), 1),
            hours_played=round(float(self.ui.hoursSpinBox.value()), 1),
            release_year=int(self.ui.yearSpinBox.value()),
            cover_path=final_cover,
        )

    def keyPressEvent(self, event: QKeyEvent) -> None:
        """Поддерживает Ctrl+S для сохранения и Escape для отмены."""
        if (
            event.key() == Qt.Key_S
            and event.modifiers() & Qt.ControlModifier
        ):
            self._on_save_clicked()
            return
        if event.key() == Qt.Key_Escape:
            self.reject()
            return
        super().keyPressEvent(event)
