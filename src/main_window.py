"""Главное окно приложения CyberGeek."""

from pathlib import Path
import sqlite3
from typing import Dict, List, Optional

from PyQt5.QtCore import QEvent, QPoint, Qt
from PyQt5.QtGui import QBrush, QColor, QKeyEvent
from PyQt5.QtWidgets import (
    QDialog,
    QFileDialog,
    QHeaderView,
    QInputDialog,
    QMainWindow,
    QMenu,
    QMessageBox,
    QTableWidgetItem,
)

from src.constants import (
    ALL_FILTER_OPTION,
    APP_NAME,
    APP_VERSION,
    COL_GENRE,
    COL_HOURS,
    COL_ID,
    COL_NOTES,
    COL_PLATFORM,
    COL_RATING,
    COL_STATUS,
    COL_TITLE,
    COL_YEAR,
    DEFAULT_HOUR_INCREMENT,
    GAME_STATUSES,
    IMAGE_FILE_FILTER,
    PREVIEW_COVER_SIZE,
    STATUS_COLORS,
    ZOOM_COVER_SIZE,
)
from src.database import DatabaseManager
from src.details_dialog import GameDetailsDialog
from src.game_dialog import GameDialog
from src.media_manager import MediaManager
from src.models import Game
from src.widgets import (
    ClickableCoverLabel,
    CoverPreviewDialog,
    NumericTableWidgetItem,
)
from ui.ui_main_window import Ui_MainWindow


class MainWindow(QMainWindow):
    """Основной класс окна трекера бэклога видеоигр CyberGeek."""

    def __init__(
        self, db: DatabaseManager, media_manager: MediaManager
    ) -> None:
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self._db = db
        self._media = media_manager
        self._games_by_id: Dict[int, Game] = {}
        self._is_reloading_filters: bool = False

        self._setup_table()
        self._setup_preview_cover()
        self._connect_signals()
        self._reload_filter_options()
        self.refresh_data()
        self.ui.statusbar.showMessage(
            "Терминал CyberGeek готов. Подсказка: ПКМ по строке — меню, "
            "СКМ — быстро +1 час, двойной клик — логи."
        )

    # -------------------------------------------------------------------------
    # Первичная настройка интерфейса
    # -------------------------------------------------------------------------
    def _setup_table(self) -> None:
        """Настраивает колонки, поведение и обработку событий мыши таблицы."""
        table = self.ui.gamesTable
        table.setColumnHidden(COL_ID, True)
        table.verticalHeader().setVisible(False)
        table.setContextMenuPolicy(Qt.CustomContextMenu)
        table.viewport().installEventFilter(self)

        header = table.horizontalHeader()
        header.setSectionResizeMode(COL_TITLE, QHeaderView.Stretch)
        header.setSectionResizeMode(COL_GENRE, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(COL_PLATFORM, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(COL_STATUS, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(COL_RATING, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(COL_HOURS, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(COL_YEAR, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(COL_NOTES, QHeaderView.ResizeToContents)

        self.ui.mainSplitter.setSizes([860, 340])

    def _setup_preview_cover(self) -> None:
        """Встраивает кликабельный виджет обложки в правую панель предпросмотра."""
        self.ui.coverPlaceholderLabel.hide()
        self.ui.coverContainerLayout.removeWidget(self.ui.coverPlaceholderLabel)
        self.ui.coverPlaceholderLabel.deleteLater()

        self.preview_cover = ClickableCoverLabel(self)
        self.preview_cover.setMinimumSize(
            PREVIEW_COVER_SIZE[0], PREVIEW_COVER_SIZE[1]
        )
        self.preview_cover.setToolTip(
            "ЛКМ — увеличить обложку | Двойной клик — открыть логи | "
            "ПКМ — сменить обложку"
        )
        self.preview_cover.left_clicked.connect(self._open_cover_zoom)
        self.preview_cover.double_clicked.connect(self._open_selected_details)
        self.preview_cover.right_clicked.connect(self._change_selected_cover)
        self.ui.coverContainerLayout.addWidget(self.preview_cover)

    def _connect_signals(self) -> None:
        """Привязывает все сигналы кнопок, меню, фильтров и таблицы."""
        # Кнопки действий
        self.ui.primaryButton.clicked.connect(self._add_game)
        self.ui.editGameButton.clicked.connect(self._edit_selected_game)
        self.ui.accentButton.clicked.connect(self._open_selected_details)
        self.ui.dangerButton.clicked.connect(self._delete_selected_game)

        # Кнопки боковой панели
        self.ui.quickPlusHourButton.clicked.connect(self._increment_selected_hour)
        self.ui.changeCoverButton.clicked.connect(self._change_selected_cover)
        self.ui.openDetailsSideButton.clicked.connect(self._open_selected_details)

        # Поиск и фильтры
        self.ui.searchLineEdit.textChanged.connect(self._apply_filters)
        self.ui.statusFilterCombo.currentIndexChanged.connect(self._apply_filters)
        self.ui.platformFilterCombo.currentIndexChanged.connect(
            self._apply_filters
        )
        self.ui.genreFilterCombo.currentIndexChanged.connect(self._apply_filters)
        self.ui.resetFiltersButton.clicked.connect(self._reset_filters)

        # События таблицы
        self.ui.gamesTable.itemSelectionChanged.connect(self._update_preview_panel)
        self.ui.gamesTable.itemDoubleClicked.connect(
            lambda _item: self._open_selected_details()
        )
        self.ui.gamesTable.customContextMenuRequested.connect(
            self._show_table_context_menu
        )

        # Пункты верхнего меню
        self.ui.actionAddGame.triggered.connect(self._add_game)
        self.ui.actionAddPlatform.triggered.connect(self._add_platform_dialog)
        self.ui.actionExportCsv.triggered.connect(self._export_csv_dialog)
        self.ui.actionExit.triggered.connect(self.close)

        self.ui.actionOpenDetails.triggered.connect(self._open_selected_details)
        self.ui.actionEditGame.triggered.connect(self._edit_selected_game)
        self.ui.actionDeleteGame.triggered.connect(self._delete_selected_game)
        self.ui.actionRefresh.triggered.connect(self.refresh_data)

        self.ui.actionHotkeys.triggered.connect(self._show_hotkeys_dialog)
        self.ui.actionAbout.triggered.connect(self._show_about_dialog)

    # -------------------------------------------------------------------------
    # Загрузка данных и обновление UI
    # -------------------------------------------------------------------------
    def _reload_filter_options(self) -> None:
        """Обновляет выпадающие списки фильтров, сохраняя текущий выбор."""
        self._is_reloading_filters = True
        try:
            current_status = self.ui.statusFilterCombo.currentText()
            current_platform = self.ui.platformFilterCombo.currentData()
            current_genre = self.ui.genreFilterCombo.currentText()

            self.ui.statusFilterCombo.clear()
            self.ui.statusFilterCombo.addItem(ALL_FILTER_OPTION)
            self.ui.statusFilterCombo.addItems(GAME_STATUSES)
            idx_status = self.ui.statusFilterCombo.findText(current_status)
            if idx_status >= 0:
                self.ui.statusFilterCombo.setCurrentIndex(idx_status)

            self.ui.platformFilterCombo.clear()
            self.ui.platformFilterCombo.addItem(ALL_FILTER_OPTION, None)
            for platform in self._db.get_platforms():
                self.ui.platformFilterCombo.addItem(platform.name, platform.id)
            idx_plat = self.ui.platformFilterCombo.findData(current_platform)
            if idx_plat >= 0:
                self.ui.platformFilterCombo.setCurrentIndex(idx_plat)

            self.ui.genreFilterCombo.clear()
            self.ui.genreFilterCombo.addItem(ALL_FILTER_OPTION)
            self.ui.genreFilterCombo.addItems(self._db.get_distinct_genres())
            idx_genre = self.ui.genreFilterCombo.findText(current_genre)
            if idx_genre >= 0:
                self.ui.genreFilterCombo.setCurrentIndex(idx_genre)
        finally:
            self._is_reloading_filters = False

    def refresh_data(self, select_game_id: Optional[int] = None) -> None:
        """Перезагружает фильтры, таблицу игр и общую статистику."""
        previously_selected = select_game_id or self._get_selected_game_id()
        self._reload_filter_options()
        self._populate_table(select_game_id=previously_selected)
        self._update_stats_panel()

    def _apply_filters(self) -> None:
        """Перестраивает таблицу при изменении поисковой строки или фильтров."""
        if self._is_reloading_filters:
            return
        self._populate_table(select_game_id=self._get_selected_game_id())

    def _reset_filters(self) -> None:
        """Сбрасывает строку поиска и все фильтры к значениям по умолчанию."""
        self._is_reloading_filters = True
        try:
            self.ui.searchLineEdit.clear()
            self.ui.statusFilterCombo.setCurrentIndex(0)
            self.ui.platformFilterCombo.setCurrentIndex(0)
            self.ui.genreFilterCombo.setCurrentIndex(0)
        finally:
            self._is_reloading_filters = False
        self._populate_table()
        self.ui.statusbar.showMessage("Фильтры сброшены.", 2500)

    def _populate_table(self, select_game_id: Optional[int] = None) -> None:
        """Заполняет QTableWidget отфильтрованным списком игр из SQLite."""
        games = self._db.get_games(
            search_text=self.ui.searchLineEdit.text(),
            status_filter=self.ui.statusFilterCombo.currentText(),
            platform_id=self.ui.platformFilterCombo.currentData(),
            genre_filter=self.ui.genreFilterCombo.currentText(),
        )
        self._games_by_id = {g.id: g for g in games if g.id is not None}

        table = self.ui.gamesTable
        table.setSortingEnabled(False)
        table.setRowCount(len(games))

        row_to_select = 0 if games else -1
        for row_idx, game in enumerate(games):
            if select_game_id is not None and game.id == select_game_id:
                row_to_select = row_idx

            id_item = QTableWidgetItem(str(game.id))
            id_item.setData(Qt.UserRole, game.id)
            table.setItem(row_idx, COL_ID, id_item)

            title_item = QTableWidgetItem(game.title)
            title_item.setData(Qt.UserRole, game.id)
            table.setItem(row_idx, COL_TITLE, title_item)

            table.setItem(row_idx, COL_GENRE, QTableWidgetItem(game.genre))
            table.setItem(
                row_idx, COL_PLATFORM, QTableWidgetItem(game.platform_name)
            )

            status_item = QTableWidgetItem(game.status)
            status_color = STATUS_COLORS.get(game.status, "#E6EAF2")
            status_item.setForeground(QBrush(QColor(status_color)))
            status_item.setTextAlignment(Qt.AlignCenter)
            table.setItem(row_idx, COL_STATUS, status_item)

            rating_text = f"{game.rating:.1f}" if game.rating > 0 else "—"
            rating_item = NumericTableWidgetItem(rating_text, game.rating)
            rating_item.setTextAlignment(Qt.AlignCenter)
            table.setItem(row_idx, COL_RATING, rating_item)

            hours_item = NumericTableWidgetItem(
                f"{game.hours_played:.1f} ч", game.hours_played
            )
            hours_item.setTextAlignment(Qt.AlignCenter)
            table.setItem(row_idx, COL_HOURS, hours_item)

            year_item = NumericTableWidgetItem(
                str(game.release_year), game.release_year
            )
            year_item.setTextAlignment(Qt.AlignCenter)
            table.setItem(row_idx, COL_YEAR, year_item)

            notes_item = NumericTableWidgetItem(
                str(game.notes_count), game.notes_count
            )
            notes_item.setTextAlignment(Qt.AlignCenter)
            table.setItem(row_idx, COL_NOTES, notes_item)

        table.setSortingEnabled(True)

        if row_to_select >= 0:
            table.selectRow(row_to_select)
        else:
            table.clearSelection()
            self._update_preview_panel()

    def _update_stats_panel(self) -> None:
        """Обновляет прогресс-бар и сводные показатели библиотеки."""
        stats = self._db.get_library_stats()
        self.ui.quickStatsLabel.setText(
            f"Игр: {stats.total_games}  |  "
            f"Пройдено: {stats.completed_games}  |  "
            f"В процессе: {stats.playing_games}  |  "
            f"Логов: {stats.total_notes}"
        )
        self.ui.completionProgressBar.setValue(stats.completion_percent)
        self.ui.completionProgressBar.setFormat(
            f"{stats.completion_percent}% ({stats.completed_games}/{stats.total_games})"
        )
        self.ui.totalHoursLabel.setText(
            f"Всего часов: {stats.total_hours:.1f} ч"
        )
        self.ui.avgRatingLabel.setText(
            f"Средняя оценка: {stats.average_rating:.2f} / 10"
        )

    def _get_selected_game_id(self) -> Optional[int]:
        """Возвращает ID выделенной в таблице игры или None."""
        selected_rows = self.ui.gamesTable.selectionModel().selectedRows()
        if not selected_rows:
            return None
        row = selected_rows[0].row()
        item = self.ui.gamesTable.item(row, COL_ID)
        if item is None:
            return None
        return int(item.data(Qt.UserRole))

    def _get_selected_game(self) -> Optional[Game]:
        """Возвращает объект выделенной игры."""
        game_id = self._get_selected_game_id()
        if game_id is None:
            return None
        return self._games_by_id.get(game_id) or self._db.get_game_by_id(game_id)

    def _update_preview_panel(self) -> None:
        """Обновляет правую карточку предпросмотра для выбранной игры."""
        game = self._get_selected_game()
        has_selection = game is not None

        for btn in (
            self.ui.editGameButton,
            self.ui.accentButton,
            self.ui.dangerButton,
            self.ui.quickPlusHourButton,
            self.ui.changeCoverButton,
            self.ui.openDetailsSideButton,
        ):
            btn.setEnabled(has_selection)

        if game is None:
            self.ui.previewTitleLabel.setText("Выберите игру в списке")
            self.ui.previewMetaLabel.setText("Жанр: — | Платформа: —")
            self.ui.previewRatingLabel.setText("Оценка: — | Время: —")
            self.ui.previewNotesCountLabel.setText("Комментариев и логов: 0")
            self.preview_cover.setPixmap(
                self._media.load_pixmap("", PREVIEW_COVER_SIZE)
            )
            return

        self.ui.previewTitleLabel.setText(game.title)
        self.ui.previewMetaLabel.setText(
            f"{game.genre}  •  {game.platform_name}  •  {game.release_year}\n"
            f"Статус: {game.status}"
        )
        rating_str = f"{game.rating:.1f} / 10" if game.rating > 0 else "не оценено"
        self.ui.previewRatingLabel.setText(
            f"Оценка: {rating_str}  |  {game.hours_played:.1f} ч"
        )
        self.ui.previewNotesCountLabel.setText(
            f"Комментариев и логов прохождения: {game.notes_count}"
        )
        self.preview_cover.setPixmap(
            self._media.load_pixmap(game.cover_path, PREVIEW_COVER_SIZE)
        )

    # -------------------------------------------------------------------------
    # CRUD-действия и диалоги
    # -------------------------------------------------------------------------
    def _add_game(self) -> None:
        """Открывает форму добавления новой игры."""
        dialog = GameDialog(
            platforms=self._db.get_platforms(),
            media_manager=self._media,
            parent=self,
        )
        if dialog.exec_() == QDialog.Accepted:
            try:
                new_game = dialog.build_game()
                new_id = self._db.add_game(new_game)
                self.refresh_data(select_game_id=new_id)
                self.ui.statusbar.showMessage(
                    f"Игра «{new_game.title}» добавлена в библиотеку.", 3500
                )
            except Exception as exc:
                QMessageBox.critical(
                    self,
                    "Ошибка добавления",
                    f"Не удалось сохранить игру:\n{exc}",
                )

    def _edit_selected_game(self) -> None:
        """Открывает форму редактирования выбранной игры."""
        game = self._get_selected_game()
        if game is None:
            return
        dialog = GameDialog(
            platforms=self._db.get_platforms(),
            media_manager=self._media,
            game=game,
            parent=self,
        )
        if dialog.exec_() == QDialog.Accepted:
            try:
                updated = dialog.build_game()
                self._db.update_game(updated)
                self.refresh_data(select_game_id=updated.id)
                self.ui.statusbar.showMessage(
                    f"Изменения для «{updated.title}» сохранены.", 3500
                )
            except Exception as exc:
                QMessageBox.critical(
                    self,
                    "Ошибка редактирования",
                    f"Не удалось обновить данные игры:\n{exc}",
                )

    def _open_selected_details(self) -> None:
        """Открывает окно деталей и логов прохождения для выбранной игры."""
        game_id = self._get_selected_game_id()
        if game_id is None:
            return
        dialog = GameDetailsDialog(
            db=self._db,
            media_manager=self._media,
            game_id=game_id,
            parent=self,
        )
        dialog.exec_()
        if dialog.data_changed:
            self.refresh_data(select_game_id=game_id)

    def _delete_selected_game(self) -> None:
        """Удаляет выбранную игру вместе с её логами после подтверждения."""
        game = self._get_selected_game()
        if game is None or game.id is None:
            return
        reply = QMessageBox.question(
            self,
            "Подтверждение удаления",
            f"Удалить игру «{game.title}» и все её комментарии/логи ({game.notes_count})?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No,
        )
        if reply != QMessageBox.Yes:
            return

        self._db.delete_game(game.id)
        self._media.remove_cover_file(game.cover_path)
        self.refresh_data()
        self.ui.statusbar.showMessage(
            f"Игра «{game.title}» удалена из библиотеки.", 3500
        )

    def _increment_selected_hour(self, game_id: Optional[int] = None) -> None:
        """Добавляет +1 час к наигранному времени игры."""
        target_id = game_id if game_id is not None else self._get_selected_game_id()
        if target_id is None:
            return
        self._db.increment_game_hours(target_id, DEFAULT_HOUR_INCREMENT)
        self.refresh_data(select_game_id=target_id)
        game = self._games_by_id.get(target_id)
        if game:
            self.ui.statusbar.showMessage(
                f"«{game.title}»: +{DEFAULT_HOUR_INCREMENT:.0f} ч "
                f"(всего {game.hours_played:.1f} ч).",
                3000,
            )

    def _change_selected_cover(self) -> None:
        """Быстро заменяет обложку выбранной игры через QFileDialog."""
        game = self._get_selected_game()
        if game is None or game.id is None:
            return
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            f"Выберите новую обложку для «{game.title}»",
            "",
            IMAGE_FILE_FILTER,
        )
        if not file_path:
            return
        try:
            old_cover = game.cover_path
            new_cover = self._media.import_cover(file_path)
            self._db.update_game_cover(game.id, new_cover)
            if old_cover and old_cover != new_cover:
                self._media.remove_cover_file(old_cover)
            self.refresh_data(select_game_id=game.id)
            self.ui.statusbar.showMessage(
                f"Обложка для «{game.title}» обновлена.", 3000
            )
        except Exception as exc:
            QMessageBox.critical(
                self,
                "Ошибка загрузки обложки",
                f"Не удалось импортировать изображение:\n{exc}",
            )

    def _open_cover_zoom(self) -> None:
        """Открывает полноразмерный предпросмотр обложки выбранной игры."""
        game = self._get_selected_game()
        if game is None:
            return
        pixmap = self._media.load_pixmap(game.cover_path, ZOOM_COVER_SIZE)
        preview = CoverPreviewDialog(game.title, pixmap, parent=self)
        preview.exec_()

    def _add_platform_dialog(self) -> None:
        """Добавляет новую игровую платформу через стандартный QInputDialog."""
        name, ok = QInputDialog.getText(
            self,
            "Новая платформа",
            "Введите название игровой платформы (например, Meta Quest 3):",
        )
        if not ok or not name.strip():
            return
        try:
            platform = self._db.add_platform(name)
            self._reload_filter_options()
            self.ui.statusbar.showMessage(
                f"Платформа «{platform.name}» добавлена в справочник.", 3500
            )
        except sqlite3.IntegrityError:
            QMessageBox.warning(
                self,
                "Дубликат платформы",
                f"Платформа «{name.strip()}» уже существует в базе данных.",
            )

    def _export_csv_dialog(self) -> None:
        """Экспортирует библиотеку игр в CSV через стандартный QFileDialog."""
        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "Экспорт библиотеки CyberGeek в CSV",
            "cybergeek_library.csv",
            "CSV-файлы (*.csv);;Все файлы (*.*)",
        )
        if not file_path:
            return
        try:
            count = self._db.export_to_csv(Path(file_path))
            QMessageBox.information(
                self,
                "Экспорт завершён",
                f"Успешно экспортировано записей: {count}\nФайл: {file_path}",
            )
        except OSError as exc:
            QMessageBox.critical(
                self,
                "Ошибка экспорта",
                f"Не удалось сохранить CSV-файл:\n{exc}",
            )

    def _show_hotkeys_dialog(self) -> None:
        """Показывает справку по управлению с клавиатуры и мыши."""
        QMessageBox.information(
            self,
            "Горячие клавиши и управление",
            "Клавиатура:\n"
            "• Ctrl+N / Insert — добавить новую игру\n"
            "• Enter — открыть логи и комментарии выбранной игры\n"
            "• F2 / Ctrl+E — редактировать выбранную игру\n"
            "• Delete — удалить выбранную игру\n"
            "• Ctrl+F — перейти к поиску\n"
            "• F5 — обновить данные\n"
            "• Esc — сбросить фильтры\n\n"
            "Мышь:\n"
            "• Двойной клик по строке таблицы — открыть логи и детали\n"
            "• Правый клик (ПКМ) по строке — контекстное меню\n"
            "• Средний клик (СКМ) по строке — быстро добавить +1 час\n"
            "• ЛКМ по обложке — увеличить; ПКМ по обложке — сменить файл",
        )

    def _show_about_dialog(self) -> None:
        """Показывает информационное окно о программе."""
        QMessageBox.about(
            self,
            f"О программе {APP_NAME}",
            f"<h3>{APP_NAME} v{APP_VERSION}</h3>"
            "<p>Персональный трекер бэклога и библиотека видеоигр "
            "в стиле <b>Cyberpunk: Edgerunners</b>.</p>"
            "<p>Стек технологий: Python, PyQt5, Qt Designer, SQLite3.</p>",
        )

    # -------------------------------------------------------------------------
    # Обработка событий мыши и клавиатуры
    # -------------------------------------------------------------------------
    def _show_table_context_menu(self, position: QPoint) -> None:
        """Отображает контекстное меню при правом клике по таблице игр."""
        row = self.ui.gamesTable.rowAt(position.y())
        if row < 0:
            return
        self.ui.gamesTable.selectRow(row)
        game = self._get_selected_game()
        if game is None or game.id is None:
            return

        menu = QMenu(self)
        action_details = menu.addAction("Открыть логи и комментарии")
        action_edit = menu.addAction("Редактировать игру")
        action_plus_hour = menu.addAction("Добавить +1 час")
        action_cover = menu.addAction("Сменить обложку...")

        status_menu = menu.addMenu("Сменить статус")
        status_actions = {}
        for status_name in GAME_STATUSES:
            act = status_menu.addAction(status_name)
            act.setCheckable(True)
            act.setChecked(game.status == status_name)
            status_actions[act] = status_name

        menu.addSeparator()
        action_delete = menu.addAction("Удалить игру")

        chosen = menu.exec_(self.ui.gamesTable.viewport().mapToGlobal(position))
        if chosen is None:
            return
        if chosen == action_details:
            self._open_selected_details()
        elif chosen == action_edit:
            self._edit_selected_game()
        elif chosen == action_plus_hour:
            self._increment_selected_hour(game.id)
        elif chosen == action_cover:
            self._change_selected_cover()
        elif chosen == action_delete:
            self._delete_selected_game()
        elif chosen in status_actions:
            new_status = status_actions[chosen]
            self._db.update_game_status(game.id, new_status)
            self.refresh_data(select_game_id=game.id)
            self.ui.statusbar.showMessage(
                f"Статус «{game.title}» изменён на «{new_status}».", 3000
            )

    def eventFilter(self, source, event) -> bool:
        """Перехватывает нажатие средней кнопки мыши по строке таблицы (+1 час)."""
        if (
            source is self.ui.gamesTable.viewport()
            and event.type() == QEvent.MouseButtonPress
            and event.button() == Qt.MiddleButton
        ):
            row = self.ui.gamesTable.rowAt(event.pos().y())
            if row >= 0:
                self.ui.gamesTable.selectRow(row)
                item = self.ui.gamesTable.item(row, COL_ID)
                if item is not None:
                    self._increment_selected_hour(int(item.data(Qt.UserRole)))
                    return True
        return super().eventFilter(source, event)

    def keyPressEvent(self, event: QKeyEvent) -> None:
        """Обрабатывает глобальные горячие клавиши главного окна."""
        key = event.key()
        modifiers = event.modifiers()

        if modifiers & Qt.ControlModifier:
            if key == Qt.Key_N:
                self._add_game()
                return
            if key == Qt.Key_E:
                self._edit_selected_game()
                return
            if key == Qt.Key_F:
                self.ui.searchLineEdit.setFocus()
                self.ui.searchLineEdit.selectAll()
                return

        if key == Qt.Key_Insert:
            self._add_game()
            return
        if key == Qt.Key_F2:
            self._edit_selected_game()
            return
        if key == Qt.Key_F5:
            self.refresh_data()
            self.ui.statusbar.showMessage("Библиотека обновлена.", 2000)
            return
        if key == Qt.Key_Escape:
            self._reset_filters()
            return
        if key == Qt.Key_Delete and not self.ui.searchLineEdit.hasFocus():
            self._delete_selected_game()
            return
        if (
            key in (Qt.Key_Return, Qt.Key_Enter)
            and not self.ui.searchLineEdit.hasFocus()
        ):
            self._open_selected_details()
            return

        super().keyPressEvent(event)
