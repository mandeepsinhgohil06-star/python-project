"""
Weather-Based Health Alert Routes

- Fetch weather for a city
- Generate health alerts based on conditions
"""

from flask import Blueprint, render_template, request, flash
from app.weather_service import get_weather, generate_health_alerts
from app.models import WeatherAlert
from app import db

weather_bp = Blueprint("weather", __name__)


@weather_bp.route("/alerts", methods=["GET", "POST"])
def alerts():
    """Get weather data and health alerts for a city."""
    weather_data = None
    health_alerts = []
    city = ""

    if request.method == "POST":
        city = request.form.get("city", "").strip()
        if not city:
            flash("Please enter a city name.", "error")
        else:
            weather_data = get_weather(city)
            health_alerts = generate_health_alerts(weather_data)

            # Save alerts to database
            for alert in health_alerts:
                wa = WeatherAlert(
                    alert_type=alert["type"],
                    city=weather_data["city"],
                    message=alert["message"],
                    temperature=weather_data["temperature"],
                    humidity=weather_data["humidity"],
                )
                db.session.add(wa)
            db.session.commit()

    # Get recent alerts from database
    recent_alerts = WeatherAlert.query.order_by(WeatherAlert.timestamp.desc()).limit(10).all()

    return render_template(
        "weather/alerts.html",
        weather_data=weather_data,
        health_alerts=health_alerts,
        city=city,
        recent_alerts=recent_alerts,
    )
