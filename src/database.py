"""Слой доступа к базе данных SQLite для приложения CyberGeek.

Схема базы данных включает три связанные таблицы:
1. platforms — справочник игровых платформ;
2. games — основная библиотека видеоигр (внешний ключ на platforms);
3. game_notes — комментарии и логи прохождения (внешний ключ на games).
"""

import csv
from datetime import datetime
from pathlib import Path
import sqlite3
from typing import List, Optional

from src.constants import (
    ALL_FILTER_OPTION,
    DEFAULT_PLATFORMS,
    NOTE_TYPE_BUILD,
    NOTE_TYPE_COMMENT,
    NOTE_TYPE_IMPRESSION,
    NOTE_TYPE_LOG,
    STATUS_COMPLETED,
    STATUS_DROPPED,
    STATUS_PLANNED,
    STATUS_PLAYING,
)
from src.models import Game, GameNote, LibraryStats, Platform


class DatabaseManager:
    """Менеджер подключения и CRUD-операций с базой данных SQLite."""

    def __init__(self, db_path: Path) -> None:
        self._db_path = Path(db_path)
        self._db_path.parent.mkdir(parents=True, exist_ok=True)
        self.initialize()

    def _connect(self) -> sqlite3.Connection:
        """Открывает соединение с SQLite и включает контроль внешних ключей."""
        conn = sqlite3.connect(str(self._db_path))
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON;")
        return conn

    @staticmethod
    def _now_iso() -> str:
        """Возвращает текущую дату и время в читаемом формате."""
        return datetime.now().strftime("%Y-%m-%d %H:%M")

    def initialize(self) -> None:
        """Создаёт структуру таблиц и наполняет справочники при первом запуске."""
        with self._connect() as conn:
            conn.executescript(
                """
                CREATE TABLE IF NOT EXISTS platforms (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL UNIQUE
                );

                CREATE TABLE IF NOT EXISTS games (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    genre TEXT NOT NULL,
                    platform_id INTEGER NOT NULL,
                    status TEXT NOT NULL,
                    rating REAL NOT NULL DEFAULT 0.0,
                    hours_played REAL NOT NULL DEFAULT 0.0,
                    release_year INTEGER NOT NULL DEFAULT 2024,
                    cover_path TEXT NOT NULL DEFAULT '',
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL,
                    FOREIGN KEY (platform_id)
                        REFERENCES platforms (id)
                        ON DELETE RESTRICT
                );

                CREATE TABLE IF NOT EXISTS game_notes (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    game_id INTEGER NOT NULL,
                    note_type TEXT NOT NULL,
                    content TEXT NOT NULL,
                    hours_mark REAL NOT NULL DEFAULT 0.0,
                    created_at TEXT NOT NULL,
                    FOREIGN KEY (game_id)
                        REFERENCES games (id)
                        ON DELETE CASCADE
                );
                """
            )
            self._seed_platforms(conn)
            self._seed_sample_data(conn)

    def _seed_platforms(self, conn: sqlite3.Connection) -> None:
        """Добавляет базовый список игровых платформ, если они отсутствуют."""
        conn.executemany(
            "INSERT OR IGNORE INTO platforms (name) VALUES (?);",
            [(platform,) for platform in DEFAULT_PLATFORMS],
        )

    def _seed_sample_data(self, conn: sqlite3.Connection) -> None:
        """Наполняет базу стартовыми играми и логами при абсолютно пустой БД."""
        row = conn.execute("SELECT COUNT(*) AS cnt FROM games;").fetchone()
        if row["cnt"] > 0:
            return

        platform_map = {
            r["name"]: r["id"]
            for r in conn.execute("SELECT id, name FROM platforms;").fetchall()
        }
        now = self._now_iso()

        sample_games = [
            (
                "Cyberpunk 2077: Phantom Liberty",
                "Action RPG",
                platform_map.get("PC", 1),
                STATUS_COMPLETED,
                9.5,
                118.5,
                2023,
                [
                    (
                        NOTE_TYPE_BUILD,
                        "Собрал билд нетраннера + сандевистан через ветку "
                        "интеллекта и реакции. В Догтауне работает идеально.",
                        64.0,
                    ),
                    (
                        NOTE_TYPE_IMPRESSION,
                        "Финал дополнения и музыка в титрах — абсолютный топ. "
                        "Лучшая атмосфера Найт-Сити.",
                        118.5,
                    ),
                ],
            ),
            (
                "Elden Ring: Shadow of the Erdtree",
                "Action RPG",
                platform_map.get("PC", 1),
                STATUS_PLAYING,
                9.2,
                84.0,
                2024,
                [
                    (
                        NOTE_TYPE_LOG,
                        "Побеждён Мессмер Колосажатель с 14-й попытки. "
                        "Дальше иду исследовать руины Рауха.",
                        79.5,
                    ),
                ],
            ),
            (
                "Baldur's Gate 3",
                "RPG",
                platform_map.get("PC", 1),
                STATUS_PLAYING,
                9.8,
                62.0,
                2023,
                [
                    (
                        NOTE_TYPE_COMMENT,
                        "Перешёл в 3-й акт. Вариативность диалогов и квестов "
                        "просто поражает.",
                        60.0,
                    ),
                ],
            ),
            (
                "Hollow Knight",
                "Metroidvania",
                platform_map.get("Nintendo Switch", 1),
                STATUS_COMPLETED,
                9.0,
                46.5,
                2017,
                [
                    (
                        NOTE_TYPE_LOG,
                        "Прошёл Колизей Глупцов и победил Лучезарность. "
                        "Пантеон оставлю на потом.",
                        46.5,
                    ),
                ],
            ),
            (
                "Ghostrunner 2",
                "Action RPG",
                platform_map.get("PlayStation 5", 1),
                STATUS_PLANNED,
                0.0,
                0.0,
                2023,
                [
                    (
                        NOTE_TYPE_COMMENT,
                        "Отложено на выходные: хочется динамичного "
                        "киберпанк-паркура.",
                        0.0,
                    ),
                ],
            ),
        ]

        for (
            title,
            genre,
            platform_id,
            status,
            rating,
            hours,
            year,
            notes,
        ) in sample_games:
            cursor = conn.execute(
                """
                INSERT INTO games (
                    title, genre, platform_id, status, rating,
                    hours_played, release_year, cover_path,
                    created_at, updated_at
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, '', ?, ?);
                """,
                (title, genre, platform_id, status, rating, hours, year, now, now),
            )
            game_id = cursor.lastrowid
            for note_type, content, hours_mark in notes:
                conn.execute(
                    """
                    INSERT INTO game_notes (
                        game_id, note_type, content, hours_mark, created_at
                    )
                    VALUES (?, ?, ?, ?, ?);
                    """,
                    (game_id, note_type, content, hours_mark, now),
                )

    # -------------------------------------------------------------------------
    # Операции с таблицей platforms
    # -------------------------------------------------------------------------
    def get_platforms(self) -> List[Platform]:
        """Возвращает отсортированный список всех игровых платформ."""
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT id, name FROM platforms ORDER BY name COLLATE NOCASE;"
            ).fetchall()
        return [Platform(id=r["id"], name=r["name"]) for r in rows]

    def add_platform(self, name: str) -> Platform:
        """Добавляет новую платформу в справочник и возвращает её модель."""
        cleaned = name.strip()
        if not cleaned:
            raise ValueError("Название платформы не может быть пустым.")
        with self._connect() as conn:
            cursor = conn.execute(
                "INSERT INTO platforms (name) VALUES (?);",
                (cleaned,),
            )
            return Platform(id=int(cursor.lastrowid), name=cleaned)

    def get_distinct_genres(self) -> List[str]:
        """Возвращает список уникальных жанров, присутствующих в библиотеке."""
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT DISTINCT genre FROM games ORDER BY genre COLLATE NOCASE;"
            ).fetchall()
        return [r["genre"] for r in rows if r["genre"]]

    # -------------------------------------------------------------------------
    # Операции с таблицей games
    # -------------------------------------------------------------------------
    @staticmethod
    def _row_to_game(row: sqlite3.Row) -> Game:
        """Преобразует строку выборки SQLite в объект Game."""
        return Game(
            id=row["id"],
            title=row["title"],
            genre=row["genre"],
            platform_id=row["platform_id"],
            platform_name=row["platform_name"],
            status=row["status"],
            rating=float(row["rating"]),
            hours_played=float(row["hours_played"]),
            release_year=int(row["release_year"]),
            cover_path=row["cover_path"] or "",
            notes_count=int(row["notes_count"]),
            created_at=row["created_at"],
            updated_at=row["updated_at"],
        )

    def get_games(
        self,
        search_text: str = "",
        status_filter: str = ALL_FILTER_OPTION,
        platform_id: Optional[int] = None,
        genre_filter: str = ALL_FILTER_OPTION,
    ) -> List[Game]:
        """Возвращает список игр с учётом поиска и фильтров."""
        query = [
            """
            SELECT
                g.id,
                g.title,
                g.genre,
                g.platform_id,
                p.name AS platform_name,
                g.status,
                g.rating,
                g.hours_played,
                g.release_year,
                g.cover_path,
                g.created_at,
                g.updated_at,
                COUNT(n.id) AS notes_count
            FROM games AS g
            INNER JOIN platforms AS p ON p.id = g.platform_id
            LEFT JOIN game_notes AS n ON n.game_id = g.id
            WHERE 1 = 1
            """
        ]
        params: List[object] = []

        cleaned_search = search_text.strip()
        if cleaned_search:
            like_pattern = f"%{cleaned_search}%"
            query.append("AND (g.title LIKE ? OR g.genre LIKE ? OR p.name LIKE ?)")
            params.extend([like_pattern, like_pattern, like_pattern])

        if status_filter and status_filter != ALL_FILTER_OPTION:
            query.append("AND g.status = ?")
            params.append(status_filter)

        if platform_id is not None:
            query.append("AND g.platform_id = ?")
            params.append(platform_id)

        if genre_filter and genre_filter != ALL_FILTER_OPTION:
            query.append("AND g.genre = ?")
            params.append(genre_filter)

        query.append("GROUP BY g.id ORDER BY g.updated_at DESC, g.id DESC;")

        with self._connect() as conn:
            rows = conn.execute(" ".join(query), params).fetchall()
        return [self._row_to_game(row) for row in rows]

    def get_game_by_id(self, game_id: int) -> Optional[Game]:
        """Возвращает полную карточку игры по идентификатору."""
        with self._connect() as conn:
            row = conn.execute(
                """
                SELECT
                    g.id,
                    g.title,
                    g.genre,
                    g.platform_id,
                    p.name AS platform_name,
                    g.status,
                    g.rating,
                    g.hours_played,
                    g.release_year,
                    g.cover_path,
                    g.created_at,
                    g.updated_at,
                    COUNT(n.id) AS notes_count
                FROM games AS g
                INNER JOIN platforms AS p ON p.id = g.platform_id
                LEFT JOIN game_notes AS n ON n.game_id = g.id
                WHERE g.id = ?
                GROUP BY g.id;
                """,
                (game_id,),
            ).fetchone()
        return self._row_to_game(row) if row else None

    def add_game(self, game: Game) -> int:
        """Добавляет новую игру в БД и возвращает присвоенный ID."""
        now = self._now_iso()
        with self._connect() as conn:
            cursor = conn.execute(
                """
                INSERT INTO games (
                    title, genre, platform_id, status, rating,
                    hours_played, release_year, cover_path,
                    created_at, updated_at
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?);
                """,
                (
                    game.title.strip(),
                    game.genre.strip(),
                    game.platform_id,
                    game.status,
                    float(game.rating),
                    float(game.hours_played),
                    int(game.release_year),
                    game.cover_path,
                    now,
                    now,
                ),
            )
            return int(cursor.lastrowid)

    def update_game(self, game: Game) -> None:
        """Обновляет все поля существующей игры."""
        if game.id is None:
            raise ValueError("Невозможно обновить игру без идентификатора.")
        now = self._now_iso()
        with self._connect() as conn:
            conn.execute(
                """
                UPDATE games
                SET
                    title = ?,
                    genre = ?,
                    platform_id = ?,
                    status = ?,
                    rating = ?,
                    hours_played = ?,
                    release_year = ?,
                    cover_path = ?,
                    updated_at = ?
                WHERE id = ?;
                """,
                (
                    game.title.strip(),
                    game.genre.strip(),
                    game.platform_id,
                    game.status,
                    float(game.rating),
                    float(game.hours_played),
                    int(game.release_year),
                    game.cover_path,
                    now,
                    game.id,
                ),
            )

    def update_game_status(self, game_id: int, status: str) -> None:
        """Быстро изменяет статус прохождения игры."""
        with self._connect() as conn:
            conn.execute(
                "UPDATE games SET status = ?, updated_at = ? WHERE id = ?;",
                (status, self._now_iso(), game_id),
            )

    def increment_game_hours(self, game_id: int, delta_hours: float = 1.0) -> None:
        """Увеличивает счётчик наигранных часов для выбранной игры."""
        with self._connect() as conn:
            conn.execute(
                """
                UPDATE games
                SET hours_played = ROUND(hours_played + ?, 1), updated_at = ?
                WHERE id = ?;
                """,
                (delta_hours, self._now_iso(), game_id),
            )

    def update_game_cover(self, game_id: int, cover_filename: str) -> None:
        """Обновляет локальный путь обложки для указанной игры."""
        with self._connect() as conn:
            conn.execute(
                "UPDATE games SET cover_path = ?, updated_at = ? WHERE id = ?;",
                (cover_filename, self._now_iso(), game_id),
            )

    def delete_game(self, game_id: int) -> None:
        """Удаляет игру и каскадно все привязанные к ней комментарии и логи."""
        with self._connect() as conn:
            conn.execute("DELETE FROM games WHERE id = ?;", (game_id,))

    # -------------------------------------------------------------------------
    # Операции с таблицей game_notes (комментарии и логи прохождения)
    # -------------------------------------------------------------------------
    def get_notes_for_game(self, game_id: int) -> List[GameNote]:
        """Возвращает список комментариев и логов прохождения игры."""
        with self._connect() as conn:
            rows = conn.execute(
                """
                SELECT id, game_id, note_type, content, hours_mark, created_at
                FROM game_notes
                WHERE game_id = ?
                ORDER BY id DESC;
                """,
                (game_id,),
            ).fetchall()
        return [
            GameNote(
                id=row["id"],
                game_id=row["game_id"],
                note_type=row["note_type"],
                content=row["content"],
                hours_mark=float(row["hours_mark"]),
                created_at=row["created_at"],
            )
            for row in rows
        ]

    def add_note(self, note: GameNote) -> int:
        """Сохраняет новый комментарий или лог прохождения к игре."""
        cleaned_content = note.content.strip()
        if not cleaned_content:
            raise ValueError("Текст записи не может быть пустым.")
        now = self._now_iso()
        with self._connect() as conn:
            cursor = conn.execute(
                """
                INSERT INTO game_notes (
                    game_id, note_type, content, hours_mark, created_at
                )
                VALUES (?, ?, ?, ?, ?);
                """,
                (
                    note.game_id,
                    note.note_type,
                    cleaned_content,
                    float(note.hours_mark),
                    now,
                ),
            )
            conn.execute(
                "UPDATE games SET updated_at = ? WHERE id = ?;",
                (now, note.game_id),
            )
            return int(cursor.lastrowid)

    def delete_note(self, note_id: int) -> None:
        """Удаляет выбранный комментарий или лог прохождения по ID."""
        with self._connect() as conn:
            conn.execute("DELETE FROM game_notes WHERE id = ?;", (note_id,))

    # -------------------------------------------------------------------------
    # Статистика и экспорт
    # -------------------------------------------------------------------------
    def get_library_stats(self) -> LibraryStats:
        """Рассчитывает сводную статистику по всей библиотеке."""
        with self._connect() as conn:
            row = conn.execute(
                """
                SELECT
                    COUNT(*) AS total_games,
                    SUM(CASE WHEN status = ? THEN 1 ELSE 0 END) AS completed,
                    SUM(CASE WHEN status = ? THEN 1 ELSE 0 END) AS playing,
                    SUM(CASE WHEN status = ? THEN 1 ELSE 0 END) AS planned,
                    SUM(CASE WHEN status = ? THEN 1 ELSE 0 END) AS dropped,
                    COALESCE(SUM(hours_played), 0.0) AS total_hours,
                    COALESCE(
                        AVG(CASE WHEN rating > 0 THEN rating END), 0.0
                    ) AS avg_rating
                FROM games;
                """,
                (
                    STATUS_COMPLETED,
                    STATUS_PLAYING,
                    STATUS_PLANNED,
                    STATUS_DROPPED,
                ),
            ).fetchone()
            notes_row = conn.execute(
                "SELECT COUNT(*) AS total_notes FROM game_notes;"
            ).fetchone()

        return LibraryStats(
            total_games=int(row["total_games"] or 0),
            completed_games=int(row["completed"] or 0),
            playing_games=int(row["playing"] or 0),
            planned_games=int(row["planned"] or 0),
            dropped_games=int(row["dropped"] or 0),
            total_hours=round(float(row["total_hours"] or 0.0), 1),
            average_rating=round(float(row["avg_rating"] or 0.0), 2),
            total_notes=int(notes_row["total_notes"] or 0),
        )

    def export_to_csv(self, output_path: Path) -> int:
        """Экспортирует библиотеку игр в CSV-файл и возвращает число строк."""
        games = self.get_games()
        with open(output_path, "w", encoding="utf-8-sig", newline="") as file_obj:
            writer = csv.writer(file_obj, delimiter=";")
            writer.writerow(
                [
                    "ID",
                    "Название",
                    "Жанр",
                    "Платформа",
                    "Статус",
                    "Оценка",
                    "Часы",
                    "Год выхода",
                    "Количество логов",
                    "Обновлено",
                ]
            )
            for game in games:
                writer.writerow(
                    [
                        game.id,
                        game.title,
                        game.genre,
                        game.platform_name,
                        game.status,
                        f"{game.rating:.1f}",
                        f"{game.hours_played:.1f}",
                        game.release_year,
                        game.notes_count,
                        game.updated_at,
                    ]
                )
        return len(games)
