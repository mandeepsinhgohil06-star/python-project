from flask import Blueprint, render_template
from app.models import DiseaseAlert, Hospital

main_bp = Blueprint("main", __name__)


@main_bp.route("/")
def index():
    """Home page with dashboard overview."""
    alerts = DiseaseAlert.query.order_by(DiseaseAlert.timestamp.desc()).limit(5).all()
    hospitals = Hospital.query.filter_by(is_emergency=True).limit(5).all()
    return render_template("index.html", alerts=alerts, hospitals=hospitals)
