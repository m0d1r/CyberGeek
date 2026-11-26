# -*- coding: utf-8 -*-
"""Автогенерируемый модуль интерфейса главного окна из ui/main_window.ui."""

from PyQt5 import QtCore, QtWidgets


class Ui_MainWindow(object):
    """Класс компоновки главного окна CyberGeek."""

    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(1240, 760)
        MainWindow.setMinimumSize(QtCore.QSize(1020, 640))

        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        self.rootLayout = QtWidgets.QVBoxLayout(self.centralwidget)
        self.rootLayout.setContentsMargins(12, 10, 12, 10)
        self.rootLayout.setSpacing(10)
        self.rootLayout.setObjectName("rootLayout")

        # Header frame
        self.headerFrame = QtWidgets.QFrame(self.centralwidget)
        self.headerFrame.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.headerFrame.setObjectName("headerFrame")
        self.headerLayout = QtWidgets.QHBoxLayout(self.headerFrame)
        self.headerLayout.setContentsMargins(14, 10, 14, 10)
        self.headerLayout.setObjectName("headerLayout")

        self.brandLayout = QtWidgets.QVBoxLayout()
        self.brandLayout.setSpacing(2)
        self.brandLayout.setObjectName("brandLayout")

        self.titleLabel = QtWidgets.QLabel(self.headerFrame)
        self.titleLabel.setObjectName("titleLabel")
        self.brandLayout.addWidget(self.titleLabel)

        self.subtitleLabel = QtWidgets.QLabel(self.headerFrame)
        self.subtitleLabel.setObjectName("subtitleLabel")
        self.brandLayout.addWidget(self.subtitleLabel)

        self.headerLayout.addLayout(self.brandLayout)

        header_spacer = QtWidgets.QSpacerItem(
            40, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum
        )
        self.headerLayout.addItem(header_spacer)

        self.quickStatsLabel = QtWidgets.QLabel(self.headerFrame)
        self.quickStatsLabel.setAlignment(
            QtCore.Qt.AlignRight | QtCore.Qt.AlignVCenter
        )
        self.quickStatsLabel.setObjectName("quickStatsLabel")
        self.headerLayout.addWidget(self.quickStatsLabel)
        self.rootLayout.addWidget(self.headerFrame)

        # Filter group box
        self.filterGroupBox = QtWidgets.QGroupBox(self.centralwidget)
        self.filterGroupBox.setObjectName("filterGroupBox")
        self.filterLayout = QtWidgets.QHBoxLayout(self.filterGroupBox)
        self.filterLayout.setSpacing(8)
        self.filterLayout.setObjectName("filterLayout")

        self.searchLineEdit = QtWidgets.QLineEdit(self.filterGroupBox)
        self.searchLineEdit.setClearButtonEnabled(True)
        self.searchLineEdit.setObjectName("searchLineEdit")
        self.filterLayout.addWidget(self.searchLineEdit)

        self.statusFilterCombo = QtWidgets.QComboBox(self.filterGroupBox)
        self.statusFilterCombo.setMinimumSize(QtCore.QSize(155, 0))
        self.statusFilterCombo.setObjectName("statusFilterCombo")
        self.filterLayout.addWidget(self.statusFilterCombo)

        self.platformFilterCombo = QtWidgets.QComboBox(self.filterGroupBox)
        self.platformFilterCombo.setMinimumSize(QtCore.QSize(165, 0))
        self.platformFilterCombo.setObjectName("platformFilterCombo")
        self.filterLayout.addWidget(self.platformFilterCombo)

        self.genreFilterCombo = QtWidgets.QComboBox(self.filterGroupBox)
        self.genreFilterCombo.setMinimumSize(QtCore.QSize(155, 0))
        self.genreFilterCombo.setObjectName("genreFilterCombo")
        self.filterLayout.addWidget(self.genreFilterCombo)

        self.resetFiltersButton = QtWidgets.QPushButton(self.filterGroupBox)
        self.resetFiltersButton.setObjectName("resetFiltersButton")
        self.filterLayout.addWidget(self.resetFiltersButton)
        self.rootLayout.addWidget(self.filterGroupBox)

        # Main splitter
        self.mainSplitter = QtWidgets.QSplitter(self.centralwidget)
        self.mainSplitter.setOrientation(QtCore.Qt.Horizontal)
        self.mainSplitter.setObjectName("mainSplitter")

        # Left side: table + actions
        self.tableContainer = QtWidgets.QWidget(self.mainSplitter)
        self.tableContainer.setObjectName("tableContainer")
        self.tableContainerLayout = QtWidgets.QVBoxLayout(self.tableContainer)
        self.tableContainerLayout.setContentsMargins(0, 0, 4, 0)
        self.tableContainerLayout.setSpacing(8)
        self.tableContainerLayout.setObjectName("tableContainerLayout")

        self.gamesTable = QtWidgets.QTableWidget(self.tableContainer)
        self.gamesTable.setAlternatingRowColors(True)
        self.gamesTable.setSelectionMode(QtWidgets.QAbstractItemView.SingleSelection)
        self.gamesTable.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectRows)
        self.gamesTable.setEditTriggers(QtWidgets.QAbstractItemView.NoEditTriggers)
        self.gamesTable.setColumnCount(9)
        self.gamesTable.setRowCount(0)
        self.gamesTable.setObjectName("gamesTable")
        for col_idx in range(9):
            item = QtWidgets.QTableWidgetItem()
            self.gamesTable.setHorizontalHeaderItem(col_idx, item)
        self.tableContainerLayout.addWidget(self.gamesTable)

        self.actionButtonsLayout = QtWidgets.QHBoxLayout()
        self.actionButtonsLayout.setSpacing(8)
        self.actionButtonsLayout.setObjectName("actionButtonsLayout")

        self.primaryButton = QtWidgets.QPushButton(self.tableContainer)
        self.primaryButton.setObjectName("primaryButton")
        self.actionButtonsLayout.addWidget(self.primaryButton)

        self.editGameButton = QtWidgets.QPushButton(self.tableContainer)
        self.editGameButton.setObjectName("editGameButton")
        self.actionButtonsLayout.addWidget(self.editGameButton)

        self.accentButton = QtWidgets.QPushButton(self.tableContainer)
        self.accentButton.setObjectName("accentButton")
        self.actionButtonsLayout.addWidget(self.accentButton)

        buttons_spacer = QtWidgets.QSpacerItem(
            40, 20, QtWidgets.QSizePolicy.Expanding, QtWidgets.QSizePolicy.Minimum
        )
        self.actionButtonsLayout.addItem(buttons_spacer)

        self.dangerButton = QtWidgets.QPushButton(self.tableContainer)
        self.dangerButton.setObjectName("dangerButton")
        self.actionButtonsLayout.addWidget(self.dangerButton)

        self.tableContainerLayout.addLayout(self.actionButtonsLayout)

        # Right side: preview card
        self.previewFrame = QtWidgets.QFrame(self.mainSplitter)
        self.previewFrame.setMinimumSize(QtCore.QSize(300, 0))
        self.previewFrame.setMaximumSize(QtCore.QSize(380, 16777215))
        self.previewFrame.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.previewFrame.setObjectName("previewFrame")
        self.previewLayout = QtWidgets.QVBoxLayout(self.previewFrame)
        self.previewLayout.setContentsMargins(12, 12, 12, 12)
        self.previewLayout.setSpacing(8)
        self.previewLayout.setObjectName("previewLayout")

        self.previewTitleLabel = QtWidgets.QLabel(self.previewFrame)
        self.previewTitleLabel.setWordWrap(True)
        self.previewTitleLabel.setAlignment(QtCore.Qt.AlignCenter)
        self.previewTitleLabel.setObjectName("previewTitleLabel")
        self.previewLayout.addWidget(self.previewTitleLabel)

        self.coverContainerLayout = QtWidgets.QVBoxLayout()
        self.coverContainerLayout.setObjectName("coverContainerLayout")
        self.coverPlaceholderLabel = QtWidgets.QLabel(self.previewFrame)
        self.coverPlaceholderLabel.setMinimumSize(QtCore.QSize(240, 310))
        self.coverPlaceholderLabel.setAlignment(QtCore.Qt.AlignCenter)
        self.coverPlaceholderLabel.setObjectName("coverPlaceholderLabel")
        self.coverContainerLayout.addWidget(self.coverPlaceholderLabel)
        self.previewLayout.addLayout(self.coverContainerLayout)

        self.previewMetaLabel = QtWidgets.QLabel(self.previewFrame)
        self.previewMetaLabel.setWordWrap(True)
        self.previewMetaLabel.setAlignment(QtCore.Qt.AlignCenter)
        self.previewMetaLabel.setObjectName("previewMetaLabel")
        self.previewLayout.addWidget(self.previewMetaLabel)

        self.previewRatingLabel = QtWidgets.QLabel(self.previewFrame)
        self.previewRatingLabel.setAlignment(QtCore.Qt.AlignCenter)
        self.previewRatingLabel.setObjectName("previewRatingLabel")
        self.previewLayout.addWidget(self.previewRatingLabel)

        self.previewNotesCountLabel = QtWidgets.QLabel(self.previewFrame)
        self.previewNotesCountLabel.setAlignment(QtCore.Qt.AlignCenter)
        self.previewNotesCountLabel.setObjectName("previewNotesCountLabel")
        self.previewLayout.addWidget(self.previewNotesCountLabel)

        self.quickSideButtonsLayout = QtWidgets.QHBoxLayout()
        self.quickSideButtonsLayout.setObjectName("quickSideButtonsLayout")
        self.quickPlusHourButton = QtWidgets.QPushButton(self.previewFrame)
        self.quickPlusHourButton.setObjectName("quickPlusHourButton")
        self.quickSideButtonsLayout.addWidget(self.quickPlusHourButton)

        self.changeCoverButton = QtWidgets.QPushButton(self.previewFrame)
        self.changeCoverButton.setObjectName("changeCoverButton")
        self.quickSideButtonsLayout.addWidget(self.changeCoverButton)
        self.previewLayout.addLayout(self.quickSideButtonsLayout)

        self.openDetailsSideButton = QtWidgets.QPushButton(self.previewFrame)
        self.openDetailsSideButton.setObjectName("openDetailsSideButton")
        self.previewLayout.addWidget(self.openDetailsSideButton)

        preview_spacer = QtWidgets.QSpacerItem(
            20, 20, QtWidgets.QSizePolicy.Minimum, QtWidgets.QSizePolicy.Expanding
        )
        self.previewLayout.addItem(preview_spacer)
        self.rootLayout.addWidget(self.mainSplitter, 1)

        # Stats frame
        self.statsFrame = QtWidgets.QFrame(self.centralwidget)
        self.statsFrame.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.statsFrame.setObjectName("statsFrame")
        self.statsLayout = QtWidgets.QHBoxLayout(self.statsFrame)
        self.statsLayout.setContentsMargins(12, 8, 12, 8)
        self.statsLayout.setObjectName("statsLayout")

        self.completionLabel = QtWidgets.QLabel(self.statsFrame)
        self.completionLabel.setObjectName("completionLabel")
        self.statsLayout.addWidget(self.completionLabel)

        self.completionProgressBar = QtWidgets.QProgressBar(self.statsFrame)
        self.completionProgressBar.setProperty("value", 0)
        self.completionProgressBar.setObjectName("completionProgressBar")
        self.statsLayout.addWidget(self.completionProgressBar, 1)

        self.totalHoursLabel = QtWidgets.QLabel(self.statsFrame)
        self.totalHoursLabel.setObjectName("totalHoursLabel")
        self.statsLayout.addWidget(self.totalHoursLabel)

        self.avgRatingLabel = QtWidgets.QLabel(self.statsFrame)
        self.avgRatingLabel.setObjectName("avgRatingLabel")
        self.statsLayout.addWidget(self.avgRatingLabel)
        self.rootLayout.addWidget(self.statsFrame)

        MainWindow.setCentralWidget(self.centralwidget)

        # MenuBar
        self.menubar = QtWidgets.QMenuBar(MainWindow)
        self.menubar.setGeometry(QtCore.QRect(0, 0, 1240, 26))
        self.menubar.setObjectName("menubar")

        self.menuFile = QtWidgets.QMenu(self.menubar)
        self.menuFile.setObjectName("menuFile")
        self.menuLibrary = QtWidgets.QMenu(self.menubar)
        self.menuLibrary.setObjectName("menuLibrary")
        self.menuHelp = QtWidgets.QMenu(self.menubar)
        self.menuHelp.setObjectName("menuHelp")
        MainWindow.setMenuBar(self.menubar)

        self.statusbar = QtWidgets.QStatusBar(MainWindow)
        self.statusbar.setObjectName("statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.actionAddGame = QtWidgets.QAction(MainWindow)
        self.actionAddGame.setObjectName("actionAddGame")
        self.actionAddPlatform = QtWidgets.QAction(MainWindow)
        self.actionAddPlatform.setObjectName("actionAddPlatform")
        self.actionExportCsv = QtWidgets.QAction(MainWindow)
        self.actionExportCsv.setObjectName("actionExportCsv")
        self.actionExit = QtWidgets.QAction(MainWindow)
        self.actionExit.setObjectName("actionExit")

        self.actionOpenDetails = QtWidgets.QAction(MainWindow)
        self.actionOpenDetails.setObjectName("actionOpenDetails")
        self.actionEditGame = QtWidgets.QAction(MainWindow)
        self.actionEditGame.setObjectName("actionEditGame")
        self.actionDeleteGame = QtWidgets.QAction(MainWindow)
        self.actionDeleteGame.setObjectName("actionDeleteGame")
        self.actionRefresh = QtWidgets.QAction(MainWindow)
        self.actionRefresh.setObjectName("actionRefresh")

        self.actionHotkeys = QtWidgets.QAction(MainWindow)
        self.actionHotkeys.setObjectName("actionHotkeys")
        self.actionAbout = QtWidgets.QAction(MainWindow)
        self.actionAbout.setObjectName("actionAbout")

        self.menuFile.addAction(self.actionAddGame)
        self.menuFile.addAction(self.actionAddPlatform)
        self.menuFile.addAction(self.actionExportCsv)
        self.menuFile.addSeparator()
        self.menuFile.addAction(self.actionExit)

        self.menuLibrary.addAction(self.actionOpenDetails)
        self.menuLibrary.addAction(self.actionEditGame)
        self.menuLibrary.addAction(self.actionDeleteGame)
        self.menuLibrary.addSeparator()
        self.menuLibrary.addAction(self.actionRefresh)

        self.menuHelp.addAction(self.actionHotkeys)
        self.menuHelp.addAction(self.actionAbout)

        self.menubar.addAction(self.menuFile.menuAction())
        self.menubar.addAction(self.menuLibrary.menuAction())
        self.menubar.addAction(self.menuHelp.menuAction())

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        _tr = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(
            _tr("MainWindow", "CyberGeek — Трекер бэклога и библиотека видеоигр")
        )
        self.titleLabel.setText(
            _tr("MainWindow", "CYBERGEEK // GAME BACKLOG TERMINAL")
        )
        self.subtitleLabel.setText(
            _tr(
                "MainWindow",
                "NIGHT CITY ARCHIVE :: УЧЁТ ИГР, ОЦЕНОК, ЧАСОВ И ЛОГОВ ПРОХОЖДЕНИЯ",
            )
        )
        self.quickStatsLabel.setText(
            _tr("MainWindow", "Игр: 0 | Пройдено: 0 | Логи: 0")
        )
        self.filterGroupBox.setTitle(_tr("MainWindow", "ПОИСК И ФИЛЬТРАЦИЯ"))
        self.searchLineEdit.setPlaceholderText(
            _tr("MainWindow", "Поиск по названию или жанру (Ctrl+F)...")
        )
        self.resetFiltersButton.setText(_tr("MainWindow", "Сбросить (Esc)"))

        headers = [
            "ID",
            "Название",
            "Жанр",
            "Платформа",
            "Статус",
            "Оценка",
            "Часы",
            "Год",
            "Логи",
        ]
        for idx, title in enumerate(headers):
            self.gamesTable.horizontalHeaderItem(idx).setText(
                _tr("MainWindow", title)
            )

        self.primaryButton.setText(_tr("MainWindow", "+ Добавить игру (Ctrl+N)"))
        self.editGameButton.setText(_tr("MainWindow", "Редактировать (F2)"))
        self.accentButton.setText(_tr("MainWindow", "Логи и детали (Enter)"))
        self.dangerButton.setText(_tr("MainWindow", "Удалить (Del)"))

        self.previewTitleLabel.setText(_tr("MainWindow", "Выберите игру в списке"))
        self.coverPlaceholderLabel.setText(_tr("MainWindow", "Обложка игры"))
        self.previewMetaLabel.setText(_tr("MainWindow", "Жанр: — | Платформа: —"))
        self.previewRatingLabel.setText(_tr("MainWindow", "Оценка: — | Время: —"))
        self.previewNotesCountLabel.setText(
            _tr("MainWindow", "Комментариев и логов: 0")
        )
        self.quickPlusHourButton.setText(_tr("MainWindow", "+1 час"))
        self.changeCoverButton.setText(_tr("MainWindow", "Обложка"))
        self.openDetailsSideButton.setText(
            _tr("MainWindow", "Открыть логи прохождения")
        )

        self.completionLabel.setText(_tr("MainWindow", "Прогресс бэклога:"))
        self.totalHoursLabel.setText(_tr("MainWindow", "Всего часов: 0.0 ч"))
        self.avgRatingLabel.setText(_tr("MainWindow", "Средняя оценка: 0.0 / 10"))

        self.menuFile.setTitle(_tr("MainWindow", "Файл"))
        self.menuLibrary.setTitle(_tr("MainWindow", "Библиотека"))
        self.menuHelp.setTitle(_tr("MainWindow", "Справка"))
        self.actionAddGame.setText(_tr("MainWindow", "Добавить игру"))
        self.actionAddPlatform.setText(_tr("MainWindow", "Добавить платформу..."))
        self.actionExportCsv.setText(
            _tr("MainWindow", "Экспорт библиотеки в CSV...")
        )
        self.actionExit.setText(_tr("MainWindow", "Выход"))
        self.actionOpenDetails.setText(_tr("MainWindow", "Открыть логи и детали"))
        self.actionEditGame.setText(_tr("MainWindow", "Редактировать игру"))
        self.actionDeleteGame.setText(_tr("MainWindow", "Удалить игру"))
        self.actionRefresh.setText(_tr("MainWindow", "Обновить (F5)"))
        self.actionHotkeys.setText(
            _tr("MainWindow", "Горячие клавиши и управление")
        )
        self.actionAbout.setText(_tr("MainWindow", "О программе CyberGeek"))
