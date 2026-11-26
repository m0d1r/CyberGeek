"""Модели данных предметной области приложения CyberGeek."""

from dataclasses import dataclass
from typing import Optional


@dataclass
class Platform:
    """Игровая платформа из справочника БД."""

    id: int
    name: str


@dataclass
class Game:
    """Запись о видеоигре в библиотеке пользователя."""

    title: str
    genre: str
    platform_id: int
    status: str
    rating: float = 0.0
    hours_played: float = 0.0
    release_year: int = 2024
    cover_path: str = ""
    id: Optional[int] = None
    platform_name: str = ""
    notes_count: int = 0
    created_at: str = ""
    updated_at: str = ""


@dataclass
class GameNote:
    """Комментарий или лог прохождения, привязанный к конкретной игре."""

    game_id: int
    note_type: str
    content: str
    hours_mark: float = 0.0
    id: Optional[int] = None
    created_at: str = ""


@dataclass
class LibraryStats:
    """Агрегированная статистика по библиотеке видеоигр."""

    total_games: int = 0
    completed_games: int = 0
    playing_games: int = 0
    planned_games: int = 0
    dropped_games: int = 0
    total_hours: float = 0.0
    average_rating: float = 0.0
    total_notes: int = 0

    @property
    def completion_percent(self) -> int:
        """Процент пройденных игр от общего числа записей."""
        if self.total_games == 0:
            return 0
        return int(round((self.completed_games / self.total_games) * 100))
