# -*- coding: utf-8 -*-
"""Автогенерируемый модуль интерфейса формы игры из ui/game_dialog.ui."""

from PyQt5 import QtCore, QtWidgets


class Ui_GameDialog(object):
    """Класс компоновки диалога добавления и редактирования игры."""

    def setupUi(self, GameDialog):
        GameDialog.setObjectName("GameDialog")
        GameDialog.resize(680, 490)
        GameDialog.setMinimumSize(QtCore.QSize(640, 460))

        self.dialogRootLayout = QtWidgets.QVBoxLayout(GameDialog)
        self.dialogRootLayout.setContentsMargins(16, 14, 16, 14)
        self.dialogRootLayout.setSpacing(12)
        self.dialogRootLayout.setObjectName("dialogRootLayout")

        self.dialogTitleLabel = QtWidgets.QLabel(GameDialog)
        self.dialogTitleLabel.setObjectName("dialogTitleLabel")
        self.dialogRootLayout.addWidget(self.dialogTitleLabel)

        self.contentLayout = QtWidgets.QHBoxLayout()
        self.contentLayout.setSpacing(14)
        self.contentLayout.setObjectName("contentLayout")

        # Form group
        self.formGroupBox = QtWidgets.QGroupBox(GameDialog)
        self.formGroupBox.setObjectName("formGroupBox")
        self.gameFormLayout = QtWidgets.QFormLayout(self.formGroupBox)
        self.gameFormLayout.setVerticalSpacing(12)
        self.gameFormLayout.setObjectName("gameFormLayout")

        self.titleFieldLabel = QtWidgets.QLabel(self.formGroupBox)
        self.titleLineEdit = QtWidgets.QLineEdit(self.formGroupBox)
        self.titleLineEdit.setObjectName("titleLineEdit")
        self.gameFormLayout.addRow(self.titleFieldLabel, self.titleLineEdit)

        self.genreFieldLabel = QtWidgets.QLabel(self.formGroupBox)
        self.genreComboBox = QtWidgets.QComboBox(self.formGroupBox)
        self.genreComboBox.setEditable(True)
        self.genreComboBox.setObjectName("genreComboBox")
        self.gameFormLayout.addRow(self.genreFieldLabel, self.genreComboBox)

        self.platformFieldLabel = QtWidgets.QLabel(self.formGroupBox)
        self.platformComboBox = QtWidgets.QComboBox(self.formGroupBox)
        self.platformComboBox.setObjectName("platformComboBox")
        self.gameFormLayout.addRow(self.platformFieldLabel, self.platformComboBox)

        self.statusFieldLabel = QtWidgets.QLabel(self.formGroupBox)
        self.statusComboBox = QtWidgets.QComboBox(self.formGroupBox)
        self.statusComboBox.setObjectName("statusComboBox")
        self.gameFormLayout.addRow(self.statusFieldLabel, self.statusComboBox)

        self.ratingFieldLabel = QtWidgets.QLabel(self.formGroupBox)
        self.ratingSpinBox = QtWidgets.QDoubleSpinBox(self.formGroupBox)
        self.ratingSpinBox.setDecimals(1)
        self.ratingSpinBox.setMaximum(10.0)
        self.ratingSpinBox.setSingleStep(0.5)
        self.ratingSpinBox.setObjectName("ratingSpinBox")
        self.gameFormLayout.addRow(self.ratingFieldLabel, self.ratingSpinBox)

        self.hoursFieldLabel = QtWidgets.QLabel(self.formGroupBox)
        self.hoursSpinBox = QtWidgets.QDoubleSpinBox(self.formGroupBox)
        self.hoursSpinBox.setDecimals(1)
        self.hoursSpinBox.setMaximum(9999.0)
        self.hoursSpinBox.setSingleStep(1.0)
        self.hoursSpinBox.setObjectName("hoursSpinBox")
        self.gameFormLayout.addRow(self.hoursFieldLabel, self.hoursSpinBox)

        self.yearFieldLabel = QtWidgets.QLabel(self.formGroupBox)
        self.yearSpinBox = QtWidgets.QSpinBox(self.formGroupBox)
        self.yearSpinBox.setMinimum(1970)
        self.yearSpinBox.setMaximum(2035)
        self.yearSpinBox.setProperty("value", 2024)
        self.yearSpinBox.setObjectName("yearSpinBox")
        self.gameFormLayout.addRow(self.yearFieldLabel, self.yearSpinBox)

        self.contentLayout.addWidget(self.formGroupBox, 1)

        # Cover group
        self.coverGroupBox = QtWidgets.QGroupBox(GameDialog)
        self.coverGroupBox.setMinimumSize(QtCore.QSize(230, 0))
        self.coverGroupBox.setObjectName("coverGroupBox")
        self.coverBoxLayout = QtWidgets.QVBoxLayout(self.coverGroupBox)
        self.coverBoxLayout.setSpacing(8)
        self.coverBoxLayout.setObjectName("coverBoxLayout")

        self.coverPreviewLabel = QtWidgets.QLabel(self.coverGroupBox)
        self.coverPreviewLabel.setMinimumSize(QtCore.QSize(190, 255))
        self.coverPreviewLabel.setAlignment(QtCore.Qt.AlignCenter)
        self.coverPreviewLabel.setObjectName("coverWidget")
        self.coverBoxLayout.addWidget(self.coverPreviewLabel)

        self.coverFileLabel = QtWidgets.QLabel(self.coverGroupBox)
        self.coverFileLabel.setAlignment(QtCore.Qt.AlignCenter)
        self.coverFileLabel.setWordWrap(True)
        self.coverFileLabel.setObjectName("coverFileLabel")
        self.coverBoxLayout.addWidget(self.coverFileLabel)

        self.coverButtonsLayout = QtWidgets.QHBoxLayout()
        self.coverButtonsLayout.setObjectName("coverButtonsLayout")
        self.selectCoverButton = QtWidgets.QPushButton(self.coverGroupBox)
        self.selectCoverButton.setObjectName("selectCoverButton")
        self.coverButtonsLayout.addWidget(self.selectCoverButton)

        self.clearCoverButton = QtWidgets.QPushButton(self.coverGroupBox)
        self.clearCoverButton.setObjectName("clearCoverButton")
        self.coverButtonsLayout.addWidget(self.clearCoverButton)
        self.coverBoxLayout.addLayout(self.coverButtonsLayout)

        self.contentLayout.addWidget(self.coverGroupBox)
        self.dialogRootLayout.addLayout(self.contentLayout, 1)

        # Footer buttons
        self.dialogFooterLayout = QtWidgets.QHBoxLayout()
        self.dialogFooterLayout.setObjectName("dialogFooterLayout")
        footer_spacer = QtWidgets.QSpacerItem(
            40, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum
        )
        self.dialogFooterLayout.addItem(footer_spacer)

        self.primaryButton = QtWidgets.QPushButton(GameDialog)
        self.primaryButton.setObjectName("primaryButton")
        self.dialogFooterLayout.addWidget(self.primaryButton)

        self.cancelButton = QtWidgets.QPushButton(GameDialog)
        self.cancelButton.setObjectName("cancelButton")
        self.dialogFooterLayout.addWidget(self.cancelButton)
        self.dialogRootLayout.addLayout(self.dialogFooterLayout)

        self.retranslateUi(GameDialog)
        QtCore.QMetaObject.connectSlotsByName(GameDialog)

    def retranslateUi(self, GameDialog):
        _tr = QtCore.QCoreApplication.translate
        GameDialog.setWindowTitle(_tr("GameDialog", "CyberGeek — Карточка игры"))
        self.dialogTitleLabel.setText(
            _tr("GameDialog", "ДОБАВЛЕНИЕ ИГРЫ В БЭКЛОГ")
        )
        self.formGroupBox.setTitle(_tr("GameDialog", "ОСНОВНЫЕ ДАННЫЕ"))
        self.titleFieldLabel.setText(_tr("GameDialog", "Название*:"))
        self.titleLineEdit.setPlaceholderText(
            _tr("GameDialog", "Например: Cyberpunk 2077")
        )
        self.genreFieldLabel.setText(_tr("GameDialog", "Жанр*:"))
        self.platformFieldLabel.setText(_tr("GameDialog", "Платформа*:"))
        self.statusFieldLabel.setText(_tr("GameDialog", "Статус:"))
        self.ratingFieldLabel.setText(_tr("GameDialog", "Оценка (0–10):"))
        self.hoursFieldLabel.setText(_tr("GameDialog", "Наиграно часов:"))
        self.hoursSpinBox.setSuffix(_tr("GameDialog", " ч"))
        self.yearFieldLabel.setText(_tr("GameDialog", "Год выхода:"))
        self.coverGroupBox.setTitle(_tr("GameDialog", "ОБЛОЖКА / ПОСТЕР"))
        self.coverPreviewLabel.setText(_tr("GameDialog", "Нет обложки"))
        self.coverFileLabel.setText(_tr("GameDialog", "Файл не выбран"))
        self.selectCoverButton.setText(_tr("GameDialog", "Выбрать..."))
        self.clearCoverButton.setText(_tr("GameDialog", "Сбросить"))
        self.primaryButton.setText(_tr("GameDialog", "Сохранить"))
        self.cancelButton.setText(_tr("GameDialog", "Отмена"))
