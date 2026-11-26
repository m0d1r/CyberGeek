"""Константы приложения CyberGeek."""

APP_NAME = "CyberGeek"
APP_VERSION = "1.0.0"
APP_TITLE = "CyberGeek — Трекер бэклога и библиотека видеоигр"

ALL_FILTER_OPTION = "Все"

STATUS_PLAYING = "В процессе"
STATUS_COMPLETED = "Пройдено"
STATUS_PLANNED = "Запланировано"
STATUS_DROPPED = "Брошено"

GAME_STATUSES = (
    STATUS_PLAYING,
    STATUS_COMPLETED,
    STATUS_PLANNED,
    STATUS_DROPPED,
)

DEFAULT_GENRES = (
    "Action RPG",
    "RPG",
    "Shooter",
    "Adventure",
    "Strategy",
    "Metroidvania",
    "Indie",
    "Survival Horror",
    "Racing",
    "Fighting",
    "Simulation",
    "Roguelike",
    "Puzzle",
)

DEFAULT_PLATFORMS = (
    "PC",
    "PlayStation 5",
    "PlayStation 4",
    "Xbox Series X/S",
    "Nintendo Switch",
    "Steam Deck",
    "Mobile",
)

NOTE_TYPE_LOG = "Лог прохождения"
NOTE_TYPE_COMMENT = "Комментарий"
NOTE_TYPE_IMPRESSION = "Впечатления"
NOTE_TYPE_BUILD = "Совет / Билд"

NOTE_TYPES = (
    NOTE_TYPE_LOG,
    NOTE_TYPE_COMMENT,
    NOTE_TYPE_IMPRESSION,
    NOTE_TYPE_BUILD,
)

# Цветовая палитра Cyberpunk: Edgerunners
COLOR_BG_DARK = "#0D0E12"
COLOR_NEON_GREEN = "#39FF14"
COLOR_CYBER_YELLOW = "#FCEE0A"
COLOR_CYBER_CYAN = "#00F0FF"
COLOR_CYBER_CRIMSON = "#FF2A6D"

STATUS_COLORS = {
    STATUS_COMPLETED: COLOR_NEON_GREEN,
    STATUS_PLAYING: COLOR_CYBER_CYAN,
    STATUS_PLANNED: COLOR_CYBER_YELLOW,
    STATUS_DROPPED: COLOR_CYBER_CRIMSON,
}

# Поддерживаемые форматы изображений обложек
IMAGE_FILE_FILTER = (
    "Изображения (*.png *.jpg *.jpeg *.webp *.bmp);;Все файлы (*.*)"
)
SUPPORTED_IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp", ".bmp"}

# Индексы столбцов основной таблицы игр
COL_ID = 0
COL_TITLE = 1
COL_GENRE = 2
COL_PLATFORM = 3
COL_STATUS = 4
COL_RATING = 5
COL_HOURS = 6
COL_YEAR = 7
COL_NOTES = 8

# Размеры отображения обложек (ширина, высота)
PREVIEW_COVER_SIZE = (240, 320)
DETAIL_COVER_SIZE = (230, 305)
DIALOG_COVER_SIZE = (190, 255)
ZOOM_COVER_SIZE = (540, 740)

DATABASE_FILENAME = "cybergeek.db"
COVERS_DIRNAME = "covers"
DATA_DIRNAME_DEV = "data"
DATA_DIRNAME_FROZEN = "cybergeek_data"

DEFAULT_HOUR_INCREMENT = 1.0
