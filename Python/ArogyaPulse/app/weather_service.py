"""
Weather Service Module

Integrates with weather API (or mock data) to fetch weather data
and generate health-related alerts based on conditions.
"""

import random
from datetime import datetime

# Mock weather data for Indian cities
MOCK_WEATHER_DATA = {
    "Delhi": {"temp": 35, "humidity": 60, "condition": "hot", "wind_speed": 12},
    "Mumbai": {"temp": 32, "humidity": 85, "condition": "humid", "wind_speed": 15},
    "Chennai": {"temp": 34, "humidity": 75, "condition": "humid", "wind_speed": 10},
    "Bangalore": {"temp": 28, "humidity": 55, "condition": "pleasant", "wind_speed": 8},
    "Kolkata": {"temp": 33, "humidity": 80, "condition": "humid", "wind_speed": 11},
    "Hyderabad": {"temp": 36, "humidity": 45, "condition": "hot", "wind_speed": 9},
    "Pune": {"temp": 30, "humidity": 50, "condition": "pleasant", "wind_speed": 7},
    "Jaipur": {"temp": 40, "humidity": 25, "condition": "extreme_hot", "wind_speed": 14},
}


def get_weather(city: str) -> dict:
    """
    Fetch weather data for a city.
    Uses mock data with slight random variation to simulate real API.
    """
    city = city.title()
    base = MOCK_WEATHER_DATA.get(city, {"temp": 30, "humidity": 50, "condition": "moderate", "wind_speed": 10})

    # Add slight random variation
    temp = base["temp"] + random.uniform(-3, 3)
    humidity = base["humidity"] + random.uniform(-5, 5)
    humidity = max(0, min(100, humidity))

    return {
        "city": city,
        "temperature": round(temp, 1),
        "humidity": round(humidity, 1),
        "condition": base["condition"],
        "wind_speed": base["wind_speed"],
        "timestamp": datetime.utcnow().isoformat(),
    }


def generate_health_alerts(weather_data: dict) -> list:
    """
    Generate health alerts based on weather conditions.

    Rules:
    - Extreme heat (>40°C): Heat stroke risk
    - High heat (>35°C): Dehydration risk
    - High humidity (>70%): Fungal infection / mosquito-borne disease risk
    - Low humidity (<30%): Respiratory dryness risk
    - Cold (<10°C): Hypothermia risk for elderly
    """
    alerts = []
    temp = weather_data["temperature"]
    humidity = weather_data["humidity"]
    city = weather_data["city"]

    if temp >= 40:
        alerts.append({
            "type": "Extreme Heat",
            "severity": "high",
            "message": f"Extreme heat in {city} ({temp}°C). Risk of heat stroke. Stay indoors, drink plenty of water, avoid direct sunlight.",
        })

    if temp >= 35:
        alerts.append({
            "type": "Dehydration Risk",
            "severity": "medium",
            "message": f"High temperature in {city} ({temp}°C). Stay hydrated, carry water, wear light clothing.",
        })

    if humidity >= 70:
        alerts.append({
            "type": "High Humidity",
            "severity": "medium",
            "message": f"High humidity in {city} ({humidity}%). Increased risk of fungal infections and mosquito-borne diseases like dengue/malaria. Use mosquito repellent.",
        })

    if humidity < 30:
        alerts.append({
            "type": "Low Humidity",
            "severity": "low",
            "message": f"Low humidity in {city} ({humidity}%). Risk of dry skin and respiratory irritation. Use moisturizer and stay hydrated.",
        })

    if temp < 10:
        alerts.append({
            "type": "Cold Weather",
            "severity": "medium",
            "message": f"Cold weather in {city} ({temp}°C). Risk of hypothermia for elderly and children. Wear warm clothing.",
        })

    if not alerts:
        alerts.append({
            "type": "Normal",
            "severity": "low",
            "message": f"Weather conditions in {city} are normal. No specific health alerts at this time.",
        })

    return alerts
