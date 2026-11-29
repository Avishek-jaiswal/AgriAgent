
from collections.abc import AsyncIterator
from contextlib import closing
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
import sqlite3


DATABASE_PATH = Path(__file__).with_name("weather_history.sqlite3")


def initialize_database() -> None:
    with closing(sqlite3.connect(DATABASE_PATH)) as connection:
        with connection:
            connection.execute("""
                CREATE TABLE IF NOT EXISTS weather_history (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    location TEXT NOT NULL,
                    country TEXT,
                    temperature_c REAL NOT NULL,
                    humidity_percent REAL NOT NULL,
                    precipitation_mm REAL NOT NULL,
                    wind_speed_kmh REAL NOT NULL,
                    weather_code INTEGER NOT NULL,
                    rain_probability_percent REAL NOT NULL,
                    created_at TEXT NOT NULL
                )
            """)
            connection.execute("""
                CREATE INDEX IF NOT EXISTS idx_weather_history_created_at
                ON weather_history(created_at DESC)
            """)


def record_weather_search(weather: dict[str, Any]) -> None:
    created_at = datetime.now(timezone.utc).isoformat(timespec="seconds")

    with closing(sqlite3.connect(DATABASE_PATH)) as connection:
        with connection:
            connection.execute("""
                INSERT INTO weather_history (
                    location,
                    country,
                    temperature_c,
                    humidity_percent,
                    precipitation_mm,
                    wind_speed_kmh,
                    weather_code,
                    rain_probability_percent,
                    created_at
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                weather["location"],
                weather["country"],
                weather["temperature_c"],
                weather["humidity_percent"],
                weather["precipitation_mm"],
                weather["wind_speed_kmh"],
                weather["weather_code"],
                weather["rain_probability_percent"],
                created_at
            ))


def get_weather_history(limit: int = 10) -> list[dict[str, Any]]:
    with closing(sqlite3.connect(DATABASE_PATH)) as connection:
        connection.row_factory = sqlite3.Row

        rows = connection.execute("""
            SELECT *
            FROM weather_history
            ORDER BY created_at DESC, id DESC
            LIMIT ?
        """, (limit,)).fetchall()

    return [dict(row) for row in rows]
