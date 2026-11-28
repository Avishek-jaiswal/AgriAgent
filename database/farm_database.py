
import sqlite3
from pathlib import Path

DATABASE_PATH = Path(__file__).with_name("weather_history.sqlite3")


def initialize_farm_database():
    with sqlite3.connect(DATABASE_PATH) as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS farms (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                farm_name TEXT NOT NULL,
                location TEXT NOT NULL,
                country TEXT NOT NULL,
                crop_type TEXT NOT NULL,
                land_area REAL NOT NULL,
                planting_date TEXT NOT NULL,
                growth_stage TEXT DEFAULT 'Planned',
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)


def register_farm(farm):
    with sqlite3.connect(DATABASE_PATH) as connection:
        cursor = connection.execute("""
            INSERT INTO farms (
                farm_name,
                location,
                country,
                crop_type,
                land_area,
                planting_date,
                growth_stage
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            farm["farm_name"],
            farm["location"],
            farm["country"],
            farm["crop_type"],
            farm["land_area"],
            farm["planting_date"],
            farm.get("growth_stage", "Planned"),
        ))

        return cursor.lastrowid


def get_all_farms():
    with sqlite3.connect(DATABASE_PATH) as connection:
        connection.row_factory = sqlite3.Row

        rows = connection.execute("""
            SELECT * FROM farms
            ORDER BY id DESC
        """).fetchall()

        return [dict(row) for row in rows]
