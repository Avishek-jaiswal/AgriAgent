
import sqlite3
from pathlib import Path
from contextlib import closing

DATABASE_PATH = Path(__file__).with_name("weather_history.sqlite3")


def initialize_farm_database():
    with closing(sqlite3.connect(DATABASE_PATH)) as connection:
        with connection:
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
            connection.execute("""
                CREATE INDEX IF NOT EXISTS idx_farms_created_at
                ON farms(created_at DESC)
            """)
            connection.execute("""
                CREATE INDEX IF NOT EXISTS idx_farms_crop_type
                ON farms(crop_type)
            """)


def register_farm(farm):
    with closing(sqlite3.connect(DATABASE_PATH)) as connection:
        with connection:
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


def get_all_farms(limit: int = 100):
    with closing(sqlite3.connect(DATABASE_PATH)) as connection:
        connection.row_factory = sqlite3.Row
        rows = connection.execute("""
            SELECT id, farm_name, location, country, crop_type, land_area,
                   planting_date, growth_stage, created_at
            FROM farms
            ORDER BY created_at DESC, id DESC
            LIMIT ?
        """, (limit,)).fetchall()
        return [dict(row) for row in rows]


def get_farm_analytics():
    with closing(sqlite3.connect(DATABASE_PATH)) as connection:
        connection.row_factory = sqlite3.Row
        row = connection.execute("""
            SELECT
                COUNT(*) AS registered_farms,
                COALESCE(SUM(land_area), 0) AS total_land_area,
                COUNT(DISTINCT crop_type) AS crop_types
            FROM farms
        """).fetchone()
        return dict(row)
