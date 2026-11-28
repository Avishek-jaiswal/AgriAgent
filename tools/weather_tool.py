
import requests


def get_weather(location: str) -> dict:
    """
    Fetch real weather information for a given location.
    """

    try:
        # Step 1: Find the location's coordinates
        geo_url = "https://geocoding-api.open-meteo.com/v1/search"

        geo_response = requests.get(
            geo_url,
            params={
                "name": location,
                "count": 1,
                "language": "en",
                "format": "json"
            },
            timeout=15
        )

        geo_response.raise_for_status()
        geo_data = geo_response.json()

        if not geo_data.get("results"):
            return {"error": f"Location not found: {location}"}

        place = geo_data["results"][0]

        latitude = place["latitude"]
        longitude = place["longitude"]

        # Step 2: Fetch actual weather data
        weather_url = "https://api.open-meteo.com/v1/forecast"

        weather_response = requests.get(
            weather_url,
            params={
                "latitude": latitude,
                "longitude": longitude,
                "current": (
                    "temperature_2m,"
                    "relative_humidity_2m,"
                    "precipitation,"
                    "weather_code,"
                    "wind_speed_10m"
                ),
                "daily": "precipitation_probability_max",
                "timezone": "auto",
                "forecast_days": 1
            },
            timeout=15
        )

        weather_response.raise_for_status()
        weather_data = weather_response.json()

        current = weather_data["current"]

        return {
            "location": place["name"],
            "country": place.get("country"),
            "temperature_c": current["temperature_2m"],
            "humidity_percent": current["relative_humidity_2m"],
            "precipitation_mm": current["precipitation"],
            "wind_speed_kmh": current["wind_speed_10m"],
            "weather_code": current["weather_code"],
            "rain_probability_percent": (
                weather_data["daily"]
                ["precipitation_probability_max"][0]
            )
        }

    except requests.RequestException as error:
        return {"error": f"Weather API error: {error}"}

    except (KeyError, IndexError, TypeError) as error:
        return {"error": f"Unexpected weather response: {error}"}
