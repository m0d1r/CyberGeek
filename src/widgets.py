"""Пользовательские виджеты интерфейса CyberGeek.

Включает:
- ClickableCoverLabel — интерактивный виджет обложки с обработкой событий мыши;
- CoverPreviewDialog — окно увеличенного просмотра постера;
- NumericTableWidgetItem — элемент таблицы для корректной числовой сортировки.
"""

from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QCursor, QKeyEvent, QMouseEvent, QPixmap
from PyQt5.QtWidgets import (
    QDialog,
    QLabel,
    QTableWidgetItem,
    QVBoxLayout,
)


class ClickableCoverLabel(QLabel):
    """Виджет обложки игры с поддержкой кликов мыши и подсветки при наведении."""

    left_clicked = pyqtSignal()
    right_clicked = pyqtSignal()
    middle_clicked = pyqtSignal()
    double_clicked = pyqtSignal()

    def __init__(self, parent=None) -> None:
        super().__init__(parent)
        self.setObjectName("coverWidget")
        self.setAlignment(Qt.AlignCenter)
        self.setCursor(QCursor(Qt.PointingHandCursor))
        self.setProperty("hovered", False)

    def _refresh_style(self) -> None:
        """Пересчитывает QSS-стили виджета после смены динамического свойства."""
        self.style().unpolish(self)
        self.style().polish(self)

    def enterEvent(self, event) -> None:
        """Подсвечивает рамку обложки при наведении курсора мыши."""
        self.setProperty("hovered", True)
        self._refresh_style()
        super().enterEvent(event)

    def leaveEvent(self, event) -> None:
        """Снимает подсветку рамки обложки при уходе курсора мыши."""
        self.setProperty("hovered", False)
        self._refresh_style()
        super().leaveEvent(event)

    def mousePressEvent(self, event: QMouseEvent) -> None:
        """Обрабатывает нажатия левой, правой и средней кнопок мыши."""
        if event.button() == Qt.LeftButton:
            self.left_clicked.emit()
        elif event.button() == Qt.RightButton:
            self.right_clicked.emit()
        elif event.button() == Qt.MiddleButton:
            self.middle_clicked.emit()
        super().mousePressEvent(event)

    def mouseDoubleClickEvent(self, event: QMouseEvent) -> None:
        """Обрабатывает двойной клик левой кнопкой мыши по обложке."""
        if event.button() == Qt.LeftButton:
            self.double_clicked.emit()
        super().mouseDoubleClickEvent(event)


class CoverPreviewDialog(QDialog):
    """Модальное окно увеличенного просмотра обложки игры."""

    def __init__(
        self, title: str, pixmap: QPixmap, parent=None
    ) -> None:
        super().__init__(parent)
        self.setWindowTitle(f"Обложка — {title}")
        self.setModal(True)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(14, 14, 14, 14)
        layout.setSpacing(8)

        image_label = QLabel(self)
        image_label.setAlignment(Qt.AlignCenter)
        image_label.setPixmap(pixmap)
        layout.addWidget(image_label)

        hint_label = QLabel(
            "Кликните мышью или нажмите Esc / Пробел, чтобы закрыть просмотр",
            self,
        )
        hint_label.setAlignment(Qt.AlignCenter)
        hint_label.setObjectName("previewMetaLabel")
        layout.addWidget(hint_label)

        self.adjustSize()

    def mousePressEvent(self, event: QMouseEvent) -> None:
        """Закрывает окно просмотра при любом клике мыши."""
        self.close()
        super().mousePressEvent(event)

    def keyPressEvent(self, event: QKeyEvent) -> None:
        """Закрывает окно просмотра по клавишам Escape или Пробел."""
        if event.key() in (Qt.Key_Escape, Qt.Key_Space):
            self.close()
            return
        super().keyPressEvent(event)


class NumericTableWidgetItem(QTableWidgetItem):
    """Ячейка таблицы, обеспечивающая числовую сортировку вместо строковой."""

    def __init__(self, display_text: str, sort_value: float) -> None:
        super().__init__(display_text)
        self._sort_value = float(sort_value)

    def __lt__(self, other: QTableWidgetItem) -> bool:
        if isinstance(other, NumericTableWidgetItem):
            return self._sort_value < other._sort_value
        return super().__lt__(other)
