"""Окно подробной карточки игры, комментариев и логов прохождения."""

from typing import Optional

from PyQt5.QtCore import Qt
from PyQt5.QtGui import QKeyEvent
from PyQt5.QtWidgets import QDialog, QListWidgetItem, QMessageBox

from src.constants import (
    DEFAULT_HOUR_INCREMENT,
    DETAIL_COVER_SIZE,
    NOTE_TYPES,
    ZOOM_COVER_SIZE,
)
from src.database import DatabaseManager
from src.game_dialog import GameDialog
from src.media_manager import MediaManager
from src.models import Game, GameNote
from src.widgets import ClickableCoverLabel, CoverPreviewDialog
from ui.ui_details_dialog import Ui_DetailsDialog


class GameDetailsDialog(QDialog):
    """Окно просмотра информации об игре и управления её логами/комментариями."""

    def __init__(
        self,
        db: DatabaseManager,
        media_manager: MediaManager,
        game_id: int,
        parent=None,
    ) -> None:
        super().__init__(parent)
        self.ui = Ui_DetailsDialog()
        self.ui.setupUi(self)

        self._db = db
        self._media = media_manager
        self._game_id = game_id
        self._game: Optional[Game] = None
        self.data_changed: bool = False

        self._setup_cover_widget()
        self.ui.noteTypeCombo.addItems(NOTE_TYPES)
        self._connect_signals()
        self._reload_all()

    def _setup_cover_widget(self) -> None:
        """Заменяет статичную заглушку из .ui на интерактивную обложку."""
        self.ui.detailCoverPlaceholder.hide()
        self.ui.detailCoverLayout.removeWidget(self.ui.detailCoverPlaceholder)
        self.ui.detailCoverPlaceholder.deleteLater()

        self.cover_label = ClickableCoverLabel(self)
        self.cover_label.setMinimumSize(
            DETAIL_COVER_SIZE[0], DETAIL_COVER_SIZE[1]
        )
        self.cover_label.setToolTip(
            "Кликните по обложке для увеличенного просмотра"
        )
        self.cover_label.left_clicked.connect(self._open_cover_zoom)
        self.cover_label.double_clicked.connect(self._open_cover_zoom)
        self.ui.detailCoverLayout.addWidget(self.cover_label)

    def _connect_signals(self) -> None:
        """Подключает сигналы элементов окна деталей."""
        self.ui.primaryButton.clicked.connect(self._add_note)
        self.ui.dangerButton.clicked.connect(self._delete_selected_note)
        self.ui.editGameButton.clicked.connect(self._edit_game)
        self.ui.plusHourButton.clicked.connect(self._add_one_hour)
        self.ui.closeButton.clicked.connect(self.accept)

    def _reload_all(self) -> None:
        """Загружает актуальные данные об игре и её заметках из БД."""
        self._game = self._db.get_game_by_id(self._game_id)
        if self._game is None:
            self.reject()
            return

        game = self._game
        self.setWindowTitle(f"CyberGeek — {game.title}")
        self.ui.gameTitleLabel.setText(game.title)
        self.ui.gameMetaLabel.setText(
            f"{game.genre}  |  {game.platform_name}  |  {game.release_year}"
        )
        rating_str = f"{game.rating:.1f}/10" if game.rating > 0 else "без оценки"
        self.ui.gameStatsLabel.setText(
            f"{game.status}\nОценка: {rating_str}  |  {game.hours_played:.1f} ч"
        )
        self.ui.hoursMarkSpinBox.setValue(game.hours_played)

        pixmap = self._media.load_pixmap(game.cover_path, DETAIL_COVER_SIZE)
        self.cover_label.setPixmap(pixmap)

        self._reload_notes()

    def _reload_notes(self) -> None:
        """Заполняет список комментариев и логов прохождения."""
        self.ui.notesListWidget.clear()
        notes = self._db.get_notes_for_game(self._game_id)
        for note in notes:
            header = (
                f"[{note.note_type}]  {note.created_at}  "
                f"({note.hours_mark:.1f} ч)"
            )
            item = QListWidgetItem(f"{header}\n{note.content}")
            item.setData(Qt.UserRole, note.id)
            self.ui.notesListWidget.addItem(item)

        self.ui.dangerButton.setEnabled(len(notes) > 0)

    def _add_note(self) -> None:
        """Добавляет новый комментарий или лог прохождения в БД."""
        text = self.ui.noteTextEdit.toPlainText().strip()
        if not text:
            QMessageBox.information(
                self,
                "Пустая запись",
                "Введите текст комментария или лога прохождения.",
            )
            self.ui.noteTextEdit.setFocus()
            return

        note = GameNote(
            game_id=self._game_id,
            note_type=self.ui.noteTypeCombo.currentText(),
            content=text,
            hours_mark=round(float(self.ui.hoursMarkSpinBox.value()), 1),
        )
        self._db.add_note(note)
        self.ui.noteTextEdit.clear()
        self.data_changed = True
        self._reload_notes()

    def _delete_selected_note(self) -> None:
        """Удаляет выбранный комментарий после подтверждения пользователя."""
        current_item = self.ui.notesListWidget.currentItem()
        if current_item is None:
            QMessageBox.information(
                self,
                "Выбор записи",
                "Выберите комментарий или лог в списке для удаления.",
            )
            return

        reply = QMessageBox.question(
            self,
            "Подтверждение удаления",
            "Удалить выбранную запись из лога прохождения?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No,
        )
        if reply != QMessageBox.Yes:
            return

        note_id = int(current_item.data(Qt.UserRole))
        self._db.delete_note(note_id)
        self.data_changed = True
        self._reload_notes()

    def _edit_game(self) -> None:
        """Открывает форму редактирования текущей игры."""
        if self._game is None:
            return
        dialog = GameDialog(
            platforms=self._db.get_platforms(),
            media_manager=self._media,
            game=self._game,
            parent=self,
        )
        if dialog.exec_() == QDialog.Accepted:
            try:
                updated_game = dialog.build_game()
                self._db.update_game(updated_game)
                self.data_changed = True
                self._reload_all()
            except Exception as exc:
                QMessageBox.critical(
                    self,
                    "Ошибка сохранения",
                    f"Не удалось обновить карточку игры:\n{exc}",
                )

    def _add_one_hour(self) -> None:
        """Быстро добавляет +1 час к времени прохождения текущей игры."""
        self._db.increment_game_hours(self._game_id, DEFAULT_HOUR_INCREMENT)
        self.data_changed = True
        self._reload_all()

    def _open_cover_zoom(self) -> None:
        """Открывает увеличенный просмотр обложки игры."""
        if self._game is None:
            return
        pixmap = self._media.load_pixmap(self._game.cover_path, ZOOM_COVER_SIZE)
        preview = CoverPreviewDialog(self._game.title, pixmap, parent=self)
        preview.exec_()

    def keyPressEvent(self, event: QKeyEvent) -> None:
        """Обрабатывает горячие клавиши: Ctrl+Enter, Delete и Escape."""
        if (
            event.key() in (Qt.Key_Return, Qt.Key_Enter)
            and event.modifiers() & Qt.ControlModifier
        ):
            self._add_note()
            return
        if (
            event.key() == Qt.Key_Delete
            and self.ui.notesListWidget.hasFocus()
        ):
            self._delete_selected_note()
            return
        if event.key() == Qt.Key_Escape:
            self.accept()
            return
        super().keyPressEvent(event)
