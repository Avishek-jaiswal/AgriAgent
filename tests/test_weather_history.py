import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from fastapi.testclient import TestClient

from backend.main import app


def weather_result(location: str) -> dict[str, str | int | float]:
    return {
        "location": location,
        "country": "India",
        "temperature_c": 24.5,
        "humidity_percent": 60,
        "precipitation_mm": 0,
        "wind_speed_kmh": 8.2,
        "weather_code": 1,
        "rain_probability_percent": 10,
    }


class WeatherHistoryTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary_directory = TemporaryDirectory()
        database_path = Path(self.temporary_directory.name) / "history.sqlite3"
        self.database_path_patch = patch(
            "database.weather_history.DATABASE_PATH", database_path
        )
        self.database_path_patch.start()

    def tearDown(self) -> None:
        self.database_path_patch.stop()
        self.temporary_directory.cleanup()

    def test_successful_searches_are_persisted_and_limited(self) -> None:
        with TestClient(app) as client:
            with patch(
                "backend.main.get_weather",
                side_effect=[
                    weather_result("Bengaluru"),
                    weather_result("Mysuru"),
                ],
            ):
                self.assertEqual(
                    client.get(
                        "/api/weather", params={"location": "Bengaluru"}
                    ).status_code,
                    200,
                )
                self.assertEqual(
                    client.get(
                        "/api/weather", params={"location": "Mysuru"}
                    ).status_code,
                    200,
                )

            response = client.get("/api/weather/history", params={"limit": 1})

        self.assertEqual(response.status_code, 200)
        history = response.json()["history"]
        self.assertEqual(len(history), 1)
        self.assertEqual(history[0]["location"], "Mysuru")
        self.assertIn("created_at", history[0])

    def test_failed_weather_search_is_not_recorded(self) -> None:
        with TestClient(app) as client:
            with patch(
                "backend.main.get_weather",
                return_value={"error": "Location not found"},
            ):
                response = client.get(
                    "/api/weather", params={"location": "Unknown"}
                )

            self.assertEqual(response.status_code, 404)
            history_response = client.get("/api/weather/history")

        self.assertEqual(history_response.status_code, 200)
        self.assertEqual(history_response.json()["history"], [])

    def test_invalid_query_parameters_are_rejected(self) -> None:
        with TestClient(app) as client:
            short_location = client.get(
                "/api/weather",
                params={"location": "A"},
            )
            excessive_limit = client.get(
                "/api/weather/history",
                params={"limit": 101},
            )

        self.assertEqual(short_location.status_code, 422)
        self.assertEqual(excessive_limit.status_code, 422)

    def test_invalid_farm_payload_is_rejected(self) -> None:
        with TestClient(app) as client:
            response = client.post(
                "/api/farms",
                json={
                    "farm_name": " ",
                    "location": "Gaur",
                    "country": "Nepal",
                    "crop_type": "rice",
                    "land_area": 0,
                    "planting_date": "2026-11-29",
                },
            )

        self.assertEqual(response.status_code, 422)


if __name__ == "__main__":
    unittest.main()
