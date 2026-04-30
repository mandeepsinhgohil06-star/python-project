"""
Disease Outbreak Alert System Routes

- Submit health reports
- Detect clusters
- Display alerts for nearby outbreaks
"""

from flask import Blueprint, render_template, request, redirect, url_for, flash
from app import db
from app.models import HealthReport, DiseaseAlert
from collections import Counter

disease_bp = Blueprint("disease", __name__)


@disease_bp.route("/alerts")
def alerts():
    """View all disease outbreak alerts."""
    all_alerts = DiseaseAlert.query.order_by(DiseaseAlert.timestamp.desc()).all()
    return render_template("disease/alerts.html", alerts=all_alerts)


@disease_bp.route("/report", methods=["GET", "POST"])
def report():
    """Submit a health report with symptoms and location."""
    if request.method == "POST":
        user_name = request.form.get("user_name", "").strip()
        symptoms = request.form.get("symptoms", "").strip()
        location = request.form.get("location", "").strip()

        if not user_name or not symptoms or not location:
            flash("All fields are required.", "error")
            return redirect(url_for("disease.report"))

        health_report = HealthReport(
            user_name=user_name,
            symptoms=symptoms,
            location=location,
        )
        db.session.add(health_report)
        db.session.commit()

        # Run cluster detection after new report
        detect_clusters()
        flash("Health report submitted successfully!", "success")
        return redirect(url_for("disease.alerts"))

    return render_template("disease/report.html")


@disease_bp.route("/reports")
def reports():
    """View all submitted health reports."""
    all_reports = HealthReport.query.order_by(HealthReport.timestamp.desc()).all()
    return render_template("disease/reports.html", reports=all_reports)


def detect_clusters():
    """
    Simple cluster detection logic:
    Group reports by location, count symptom keywords,
    and create/update alerts if a location has >= 3 reports
    with similar symptoms.
    """
    # Get all reports
    all_reports = HealthReport.query.all()

    # Group by location
    location_groups = {}
    for r in all_reports:
        loc = r.location.title()
        if loc not in location_groups:
            location_groups[loc] = []
        location_groups[loc].append(r.symptoms.lower().split(","))

    for location, symptom_lists in location_groups.items():
        if len(symptom_lists) < 3:
            continue

        # Count all symptoms in this location
        symptom_counter = Counter()
        for symptoms in symptom_lists:
            for s in symptoms:
                s = s.strip()
                if s:
                    symptom_counter[s] += 1

        # Find the most common symptom cluster
        top_symptoms = symptom_counter.most_common(5)
        if not top_symptoms:
            continue

        # Determine disease name from top symptoms
        disease_name = detect_disease_from_symptoms([s[0] for s in top_symptoms])

        # Determine severity based on report count
        report_count = len(symptom_lists)
        if report_count >= 10:
            severity = "high"
        elif report_count >= 5:
            severity = "medium"
        else:
            severity = "low"

        # Check if alert already exists for this disease + location
        existing = DiseaseAlert.query.filter_by(
            disease_name=disease_name, location=location
        ).first()

        if existing:
            existing.report_count = report_count
            existing.severity = severity
        else:
            alert = DiseaseAlert(
                disease_name=disease_name,
                location=location,
                severity=severity,
                report_count=report_count,
            )
            db.session.add(alert)

    db.session.commit()


def detect_disease_from_symptoms(symptoms: list) -> str:
    """Map common symptom clusters to disease names."""
    symptom_set = set(s.lower().strip() for s in symptoms)

    disease_symptoms = {
        "Dengue": {"fever", "rash", "joint_pain", "body_pain"},
        "Malaria": {"fever", "chills", "sweating", "headache"},
        "Cholera": {"diarrhea", "vomiting", "nausea", "dehydration"},
        "Flu": {"fever", "headache", "body_pain", "fatigue", "cough"},
        "Common Cold": {"cough", "runny_nose", "sneezing", "sore_throat"},
        "Typhoid": {"fever", "abdominal_pain", "loss_of_appetite", "diarrhea"},
        "COVID-19": {"fever", "cough", "breathing_difficulty", "fatigue"},
        "Food Poisoning": {"nausea", "vomiting", "diarrhea", "abdominal_pain"},
    }

    best_match = "Unknown Outbreak"
    best_overlap = 0

    for disease, dsymptoms in disease_symptoms.items():
        overlap = len(symptom_set & dsymptoms)
        if overlap > best_overlap:
            best_overlap = overlap
            best_match = disease

    return best_match
