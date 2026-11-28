
from typing import Any


# Crop-specific environmental reference ranges.
# These are initial illustrative thresholds, not universal agronomic limits.

CROP_PROFILES = {
    "rice": {
        "name": "Rice",
        "ideal_temp_min": 20,
        "ideal_temp_max": 35,
        "ideal_humidity_min": 60,
        "ideal_humidity_max": 85,
        "rainfall_sensitive": True,
    },
    "wheat": {
        "name": "Wheat",
        "ideal_temp_min": 15,
        "ideal_temp_max": 25,
        "ideal_humidity_min": 40,
        "ideal_humidity_max": 70,
        "rainfall_sensitive": True,
    },
    "maize": {
        "name": "Maize",
        "ideal_temp_min": 18,
        "ideal_temp_max": 32,
        "ideal_humidity_min": 45,
        "ideal_humidity_max": 75,
        "rainfall_sensitive": True,
    },
    "tomato": {
        "name": "Tomato",
        "ideal_temp_min": 18,
        "ideal_temp_max": 30,
        "ideal_humidity_min": 50,
        "ideal_humidity_max": 70,
        "rainfall_sensitive": True,
    },
}


def calculate_gdd(
    temperature_c: float,
    base_temperature: float = 10,
) -> float:
    """
    Calculate daily Growing Degree Days.

    GDD = max(0, average temperature - base temperature)

    Here, the supplied temperature is treated as the
    daily mean temperature.
    """
    return max(0, temperature_c - base_temperature)


def analyze_crop_weather(
    weather: dict[str, Any],
    crop: str,
) -> dict[str, Any]:

    crop_key = crop.lower().strip()

    if crop_key not in CROP_PROFILES:
        return {
            "error": f"Crop '{crop}' is not supported yet.",
            "supported_crops": list(CROP_PROFILES.keys()),
        }

    profile = CROP_PROFILES[crop_key]

    temperature = float(weather["temperature_c"])
    humidity = float(weather["humidity_percent"])
    rainfall = float(weather["precipitation_mm"])

    recommendations = []
    risks = []

    # Temperature analysis
    if temperature < profile["ideal_temp_min"]:
        risks.append("Low temperature")
        recommendations.append(
            "Monitor crop growth because temperatures are below the reference range."
        )

    elif temperature > profile["ideal_temp_max"]:
        risks.append("High temperature")
        recommendations.append(
            "Monitor heat stress and check soil moisture."
        )

    else:
        recommendations.append(
            "Temperature is within the crop's reference range."
        )

    # Humidity analysis
    if humidity > profile["ideal_humidity_max"]:
        risks.append("High humidity")
        recommendations.append(
            "Monitor leaves for fungal disease symptoms and ensure good field ventilation."
        )

    elif humidity < profile["ideal_humidity_min"]:
        risks.append("Low humidity")
        recommendations.append(
            "Check soil moisture and crop water requirements."
        )

    else:
        recommendations.append(
            "Humidity is within the crop's reference range."
        )

    # Rainfall analysis
    if rainfall >= 50:
        risks.append("Heavy rainfall")
        recommendations.append(
            "Inspect field drainage and check for waterlogging."
        )

    elif rainfall <= 1:
        recommendations.append(
            "Little or no rainfall recorded. Check soil moisture before irrigation."
        )

    else:
        recommendations.append(
            "Rainfall recorded. Consider it when planning irrigation."
        )

    # Calculate GDD using the available temperature value.
    gdd = calculate_gdd(temperature)

    # Overall weather assessment
    risk_level = "Low"

    if len(risks) >= 3:
        risk_level = "High"
    elif len(risks) >= 1:
        risk_level = "Moderate"

    return {
        "crop": profile["name"],
        "temperature_c": temperature,
        "humidity_percent": humidity,
        "rainfall_mm": rainfall,
        "gdd": round(gdd, 2),
        "risk_level": risk_level,
        "identified_risks": risks,
        "recommendations": recommendations,
    }
