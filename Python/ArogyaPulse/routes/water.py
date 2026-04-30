"""
Water Quality Monitoring Routes

- Check water quality for a location
- Alert if unsafe
"""

from flask import Blueprint, render_template, request, flash
from app.water_service import get_water_quality, generate_water_alerts
from app.models import WaterQualityReport
from app import db

water_bp = Blueprint("water", __name__)


@water_bp.route("/monitor", methods=["GET", "POST"])
def monitor():
    """Check water quality and get safety alerts."""
    water_data = None
    water_alerts = []
    location = ""

    if request.method == "POST":
        location = request.form.get("location", "").strip()
        if not location:
            flash("Please enter a location.", "error")
        else:
            water_data = get_water_quality(location)
            water_alerts = generate_water_alerts(water_data)

            # Save to database
            report = WaterQualityReport(
                location=water_data["location"],
                ph=water_data["ph"],
                tds=water_data["tds"],
                turbidity=water_data["turbidity"],
                is_safe=water_data["is_safe"],
            )
            db.session.add(report)
            db.session.commit()

    # Get recent reports
    recent_reports = WaterQualityReport.query.order_by(
        WaterQualityReport.timestamp.desc()
    ).limit(10).all()

    return render_template(
        "water/monitor.html",
        water_data=water_data,
        water_alerts=water_alerts,
        location=location,
        recent_reports=recent_reports,
    )
