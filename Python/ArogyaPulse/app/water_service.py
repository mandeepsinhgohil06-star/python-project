"""
Water Quality Monitoring Service

Simulates or fetches water quality data and generates
safety alerts based on pH and other parameters.
"""

import random
from datetime import datetime

# Safe ranges for water quality parameters
SAFE_RANGES = {
    "ph": (6.5, 8.5),
    "tds": (0, 500),       # Total Dissolved Solids (mg/L)
    "turbidity": (0, 5),   # NTU
}

# Mock water quality data for Indian cities
MOCK_WATER_DATA = {
    "Delhi": {"ph": 7.2, "tds": 420, "turbidity": 3.5},
    "Mumbai": {"ph": 6.8, "tds": 350, "turbidity": 2.8},
    "Chennai": {"ph": 8.1, "tds": 600, "turbidity": 6.2},
    "Bangalore": {"ph": 7.0, "tds": 280, "turbidity": 1.5},
    "Kolkata": {"ph": 6.3, "tds": 480, "turbidity": 4.8},
    "Hyderabad": {"ph": 7.5, "tds": 320, "turbidity": 2.0},
    "Pune": {"ph": 7.1, "tds": 250, "turbidity": 1.2},
    "Jaipur": {"ph": 8.6, "tds": 700, "turbidity": 8.0},
}


def get_water_quality(location: str) -> dict:
    """
    Fetch water quality data for a location.
    Uses mock data with slight random variation.
    """
    location = location.title()
    base = MOCK_WATER_DATA.get(location, {"ph": 7.0, "tds": 300, "turbidity": 2.0})

    # Add slight random variation
    ph = base["ph"] + random.uniform(-0.3, 0.3)
    tds = base["tds"] + random.uniform(-30, 30)
    turbidity = base["turbidity"] + random.uniform(-0.5, 0.5)

    # Ensure non-negative
    tds = max(0, tds)
    turbidity = max(0, turbidity)

    is_safe = (
        SAFE_RANGES["ph"][0] <= ph <= SAFE_RANGES["ph"][1]
        and tds <= SAFE_RANGES["tds"][1]
        and turbidity <= SAFE_RANGES["turbidity"][1]
    )

    return {
        "location": location,
        "ph": round(ph, 2),
        "tds": round(tds, 2),
        "turbidity": round(turbidity, 2),
        "is_safe": is_safe,
        "timestamp": datetime.utcnow().isoformat(),
    }


def generate_water_alerts(water_data: dict) -> list:
    """
    Generate alerts based on water quality parameters.
    """
    alerts = []
    ph = water_data["ph"]
    tds = water_data["tds"]
    turbidity = water_data["turbidity"]
    location = water_data["location"]

    if ph < SAFE_RANGES["ph"][0]:
        alerts.append({
            "type": "Acidic Water",
            "severity": "high",
            "message": f"Water in {location} is acidic (pH={ph}). Can cause digestive issues and metal leaching. Use filtered/RO water.",
        })
    elif ph > SAFE_RANGES["ph"][1]:
        alerts.append({
            "type": "Alkaline Water",
            "severity": "high",
            "message": f"Water in {location} is too alkaline (pH={ph}). Can cause skin irritation and plumbing issues. Use filtered water.",
        })

    if tds > SAFE_RANGES["tds"][1]:
        alerts.append({
            "type": "High TDS",
            "severity": "medium",
            "message": f"High TDS in {location} water ({tds} mg/L). May contain harmful dissolved solids. Use RO purifier.",
        })

    if turbidity > SAFE_RANGES["turbidity"][1]:
        alerts.append({
            "type": "High Turbidity",
            "severity": "medium",
            "message": f"High turbidity in {location} water ({turbidity} NTU). Water appears cloudy. Boil before drinking.",
        })

    if not alerts:
        alerts.append({
            "type": "Safe",
            "severity": "low",
            "message": f"Water quality in {location} is within safe limits. No alerts at this time.",
        })

    return alerts
