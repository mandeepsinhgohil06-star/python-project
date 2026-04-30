"""
Emergency Module Routes

- Show nearest hospitals
- Emergency contact info
"""

from flask import Blueprint, render_template, request
from app.models import Hospital

emergency_bp = Blueprint("emergency", __name__)

# Emergency contact numbers for India
EMERGENCY_CONTACTS = [
    {"name": "National Emergency", "number": "112", "description": "All emergencies (police, fire, ambulance)"},
    {"name": "Ambulance", "number": "108", "description": "Free ambulance service (JSSK)"},
    {"name": "Police", "number": "100", "description": "Police emergency"},
    {"name": "Fire", "number": "101", "description": "Fire emergency"},
    {"name": "Women Helpline", "number": "1091", "description": "Women in distress"},
    {"name": "Child Helpline", "number": "1098", "description": "Child in distress"},
    {"name": "Mental Health Helpline", "number": "9152987821", "description": "iCall mental health support"},
    {"name": "COVID Helpline", "number": "1075", "description": "COVID-19 related queries"},
]


@emergency_bp.route("/")
def index():
    """Emergency page with contacts and nearest hospitals."""
    city = request.args.get("city", "").strip()
    hospitals = []

    if city:
        hospitals = Hospital.query.filter(
            Hospital.city.ilike(f"%{city}%"),
            Hospital.is_emergency == True,
        ).all()

    # If no city specified, show all emergency hospitals
    if not hospitals and not city:
        hospitals = Hospital.query.filter_by(is_emergency=True).all()

    return render_template(
        "emergency/index.html",
        emergency_contacts=EMERGENCY_CONTACTS,
        hospitals=hospitals,
        city=city,
    )
