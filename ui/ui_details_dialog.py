# -*- coding: utf-8 -*-
"""Автогенерируемый модуль интерфейса окна деталей из ui/details_dialog.ui."""

from PyQt5 import QtCore, QtWidgets


class Ui_DetailsDialog(object):
    """Класс компоновки окна деталей игры, комментариев и логов прохождения."""

    def setupUi(self, DetailsDialog):
        DetailsDialog.setObjectName("DetailsDialog")
        DetailsDialog.resize(900, 620)
        DetailsDialog.setMinimumSize(QtCore.QSize(800, 540))

        self.detailsRootLayout = QtWidgets.QVBoxLayout(DetailsDialog)
        self.detailsRootLayout.setContentsMargins(14, 12, 14, 12)
        self.detailsRootLayout.setSpacing(10)
        self.detailsRootLayout.setObjectName("detailsRootLayout")

        self.detailsMainLayout = QtWidgets.QHBoxLayout()
        self.detailsMainLayout.setSpacing(14)
        self.detailsMainLayout.setObjectName("detailsMainLayout")

        # Left info panel
        self.infoFrame = QtWidgets.QFrame(DetailsDialog)
        self.infoFrame.setMinimumSize(QtCore.QSize(280, 0))
        self.infoFrame.setMaximumSize(QtCore.QSize(310, 16777215))
        self.infoFrame.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.infoFrame.setObjectName("infoFrame")
        self.infoFrameLayout = QtWidgets.QVBoxLayout(self.infoFrame)
        self.infoFrameLayout.setContentsMargins(12, 12, 12, 12)
        self.infoFrameLayout.setSpacing(8)
        self.infoFrameLayout.setObjectName("infoFrameLayout")

        self.detailCoverLayout = QtWidgets.QVBoxLayout()
        self.detailCoverLayout.setObjectName("detailCoverLayout")
        self.detailCoverPlaceholder = QtWidgets.QLabel(self.infoFrame)
        self.detailCoverPlaceholder.setMinimumSize(QtCore.QSize(220, 290))
        self.detailCoverPlaceholder.setAlignment(QtCore.Qt.AlignCenter)
        self.detailCoverPlaceholder.setObjectName("detailCoverPlaceholder")
        self.detailCoverLayout.addWidget(self.detailCoverPlaceholder)
        self.infoFrameLayout.addLayout(self.detailCoverLayout)

        self.gameTitleLabel = QtWidgets.QLabel(self.infoFrame)
        self.gameTitleLabel.setWordWrap(True)
        self.gameTitleLabel.setAlignment(QtCore.Qt.AlignCenter)
        self.gameTitleLabel.setObjectName("gameTitleLabel")
        self.infoFrameLayout.addWidget(self.gameTitleLabel)

        self.gameMetaLabel = QtWidgets.QLabel(self.infoFrame)
        self.gameMetaLabel.setWordWrap(True)
        self.gameMetaLabel.setAlignment(QtCore.Qt.AlignCenter)
        self.gameMetaLabel.setObjectName("gameMetaLabel")
        self.infoFrameLayout.addWidget(self.gameMetaLabel)

        self.gameStatsLabel = QtWidgets.QLabel(self.infoFrame)
        self.gameStatsLabel.setWordWrap(True)
        self.gameStatsLabel.setAlignment(QtCore.Qt.AlignCenter)
        self.gameStatsLabel.setObjectName("gameStatsLabel")
        self.infoFrameLayout.addWidget(self.gameStatsLabel)

        self.infoButtonsLayout = QtWidgets.QHBoxLayout()
        self.infoButtonsLayout.setObjectName("infoButtonsLayout")
        self.editGameButton = QtWidgets.QPushButton(self.infoFrame)
        self.editGameButton.setObjectName("editGameButton")
        self.infoButtonsLayout.addWidget(self.editGameButton)

        self.plusHourButton = QtWidgets.QPushButton(self.infoFrame)
        self.plusHourButton.setObjectName("plusHourButton")
        self.infoButtonsLayout.addWidget(self.plusHourButton)
        self.infoFrameLayout.addLayout(self.infoButtonsLayout)

        info_spacer = QtWidgets.QSpacerItem(
            20, 20, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding
        )
        self.infoFrameLayout.addItem(info_spacer)
        self.detailsMainLayout.addWidget(self.infoFrame)

        # Right notes panel
        self.notesGroupBox = QtWidgets.QGroupBox(DetailsDialog)
        self.notesGroupBox.setObjectName("notesGroupBox")
        self.notesLayout = QtWidgets.QVBoxLayout(self.notesGroupBox)
        self.notesLayout.setSpacing(8)
        self.notesLayout.setObjectName("notesLayout")

        self.notesListWidget = QtWidgets.QListWidget(self.notesGroupBox)
        self.notesListWidget.setWordWrap(True)
        self.notesListWidget.setObjectName("notesListWidget")
        self.notesLayout.addWidget(self.notesListWidget, 1)

        self.notesToolsLayout = QtWidgets.QHBoxLayout()
        self.notesToolsLayout.setObjectName("notesToolsLayout")
        self.notesHintLabel = QtWidgets.QLabel(self.notesGroupBox)
        self.notesHintLabel.setObjectName("notesHintLabel")
        self.notesToolsLayout.addWidget(self.notesHintLabel)

        tools_spacer = QtWidgets.QSpacerItem(
            40, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum
        )
        self.notesToolsLayout.addItem(tools_spacer)

        self.dangerButton = QtWidgets.QPushButton(self.notesGroupBox)
        self.dangerButton.setObjectName("dangerButton")
        self.notesToolsLayout.addWidget(self.dangerButton)
        self.notesLayout.addLayout(self.notesToolsLayout)

        self.newNoteMetaLayout = QtWidgets.QHBoxLayout()
        self.newNoteMetaLayout.setObjectName("newNoteMetaLayout")

        self.noteTypeLabel = QtWidgets.QLabel(self.notesGroupBox)
        self.newNoteMetaLayout.addWidget(self.noteTypeLabel)

        self.noteTypeCombo = QtWidgets.QComboBox(self.notesGroupBox)
        self.noteTypeCombo.setObjectName("noteTypeCombo")
        self.newNoteMetaLayout.addWidget(self.noteTypeCombo, 1)

        self.hoursMarkLabel = QtWidgets.QLabel(self.notesGroupBox)
        self.newNoteMetaLayout.addWidget(self.hoursMarkLabel)

        self.hoursMarkSpinBox = QtWidgets.QDoubleSpinBox(self.notesGroupBox)
        self.hoursMarkSpinBox.setDecimals(1)
        self.hoursMarkSpinBox.setMaximum(9999.0)
        self.hoursMarkSpinBox.setObjectName("hoursMarkSpinBox")
        self.newNoteMetaLayout.addWidget(self.hoursMarkSpinBox)
        self.notesLayout.addLayout(self.newNoteMetaLayout)

        self.noteTextEdit = QtWidgets.QTextEdit(self.notesGroupBox)
        self.noteTextEdit.setMaximumSize(QtCore.QSize(16777215, 95))
        self.noteTextEdit.setObjectName("noteTextEdit")
        self.notesLayout.addWidget(self.noteTextEdit)

        self.addNoteFooterLayout = QtWidgets.QHBoxLayout()
        add_note_spacer = QtWidgets.QSpacerItem(
            40, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum
        )
        self.addNoteFooterLayout.addItem(add_note_spacer)
        self.primaryButton = QtWidgets.QPushButton(self.notesGroupBox)
        self.primaryButton.setObjectName("primaryButton")
        self.addNoteFooterLayout.addWidget(self.primaryButton)
        self.notesLayout.addLayout(self.addNoteFooterLayout)

        self.detailsMainLayout.addWidget(self.notesGroupBox, 1)
        self.detailsRootLayout.addLayout(self.detailsMainLayout, 1)

        # Bottom close layout
        self.detailsCloseLayout = QtWidgets.QHBoxLayout()
        close_spacer = QtWidgets.QSpacerItem(
            40, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum
        )
        self.detailsCloseLayout.addItem(close_spacer)
        self.closeButton = QtWidgets.QPushButton(DetailsDialog)
        self.closeButton.setObjectName("closeButton")
        self.detailsCloseLayout.addWidget(self.closeButton)
        self.detailsRootLayout.addLayout(self.detailsCloseLayout)

        self.retranslateUi(DetailsDialog)
        QtCore.QMetaObject.connectSlotsByName(DetailsDialog)

    def retranslateUi(self, DetailsDialog):
        _tr = QtCore.QCoreApplication.translate
        DetailsDialog.setWindowTitle(
            _tr("DetailsDialog", "CyberGeek — Карточка игры и логи прохождения")
        )
        self.detailCoverPlaceholder.setText(_tr("DetailsDialog", "Обложка"))
        self.gameTitleLabel.setText(_tr("DetailsDialog", "Название игры"))
        self.gameMetaLabel.setText(_tr("DetailsDialog", "Жанр | Платформа | Год"))
        self.gameStatsLabel.setText(_tr("DetailsDialog", "Статус | Оценка | Часы"))
        self.editGameButton.setText(_tr("DetailsDialog", "Редактировать"))
        self.plusHourButton.setText(_tr("DetailsDialog", "+1 час"))
        self.notesGroupBox.setTitle(
            _tr("DetailsDialog", "КОММЕНТАРИИ И ЛОГИ ПРОХОЖДЕНИЯ")
        )
        self.notesHintLabel.setText(
            _tr(
                "DetailsDialog",
                "Подсказка: Ctrl+Enter — добавить запись, Del — удалить выбранную",
            )
        )
        self.dangerButton.setText(_tr("DetailsDialog", "Удалить запись"))
        self.noteTypeLabel.setText(_tr("DetailsDialog", "Тип записи:"))
        self.hoursMarkLabel.setText(_tr("DetailsDialog", "Отметка часов:"))
        self.hoursMarkSpinBox.setSuffix(_tr("DetailsDialog", " ч"))
        self.noteTextEdit.setPlaceholderText(
            _tr(
                "DetailsDialog",
                "Оставьте комментарий, заметку о квесте, билде или прогрессе прохождения...",
            )
        )
        self.primaryButton.setText(_tr("DetailsDialog", "+ Добавить запись"))
        self.closeButton.setText(_tr("DetailsDialog", "Закрыть (Esc)"))
