from datetime import datetime
from app import db


class HealthReport(db.Model):
    """User-submitted health report with symptoms and location."""
    id = db.Column(db.Integer, primary_key=True)
    user_name = db.Column(db.String(100), nullable=False)
    symptoms = db.Column(db.String(500), nullable=False)
    location = db.Column(db.String(200), nullable=False)
    latitude = db.Column(db.Float, default=0.0)
    longitude = db.Column(db.Float, default=0.0)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<HealthReport {self.id} by {self.user_name}>"


class DiseaseAlert(db.Model):
    """Disease outbreak alert for a location."""
    id = db.Column(db.Integer, primary_key=True)
    disease_name = db.Column(db.String(200), nullable=False)
    location = db.Column(db.String(200), nullable=False)
    severity = db.Column(db.String(20), default="low")  # low, medium, high
    report_count = db.Column(db.Integer, default=1)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<DiseaseAlert {self.disease_name} at {self.location}>"


class Hospital(db.Model):
    """Registered hospital."""
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    address = db.Column(db.String(500), nullable=False)
    phone = db.Column(db.String(20), nullable=False)
    city = db.Column(db.String(100), nullable=False)
    latitude = db.Column(db.Float, default=0.0)
    longitude = db.Column(db.Float, default=0.0)
    is_emergency = db.Column(db.Boolean, default=False)
    doctors = db.relationship("Doctor", backref="hospital", lazy=True)

    def __repr__(self):
        return f"<Hospital {self.name}>"


class Doctor(db.Model):
    """Doctor associated with a hospital."""
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    specialization = db.Column(db.String(200), nullable=False)
    hospital_id = db.Column(db.Integer, db.ForeignKey("hospital.id"), nullable=False)
    available = db.Column(db.Boolean, default=True)

    def __repr__(self):
        return f"<Doctor {self.name} - {self.specialization}>"


class Appointment(db.Model):
    """User appointment with a doctor."""
    id = db.Column(db.Integer, primary_key=True)
    patient_name = db.Column(db.String(200), nullable=False)
    patient_phone = db.Column(db.String(20), nullable=False)
    doctor_id = db.Column(db.Integer, db.ForeignKey("doctor.id"), nullable=False)
    date = db.Column(db.String(20), nullable=False)
    time = db.Column(db.String(10), nullable=False)
    status = db.Column(db.String(20), default="booked")  # booked, cancelled, completed
    notes = db.Column(db.String(500), default="")
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    doctor = db.relationship("Doctor", backref="appointments")

    def __repr__(self):
        return f"<Appointment {self.id} for {self.patient_name}>"


class WaterQualityReport(db.Model):
    """Water quality reading for a location."""
    id = db.Column(db.Integer, primary_key=True)
    location = db.Column(db.String(200), nullable=False)
    ph = db.Column(db.Float, nullable=False)
    tds = db.Column(db.Float, default=0.0)  # Total Dissolved Solids
    turbidity = db.Column(db.Float, default=0.0)
    is_safe = db.Column(db.Boolean, default=True)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<WaterQuality {self.location} pH={self.ph}>"


class WeatherAlert(db.Model):
    """Weather-based health alert."""
    id = db.Column(db.Integer, primary_key=True)
    alert_type = db.Column(db.String(100), nullable=False)
    city = db.Column(db.String(100), nullable=False)
    message = db.Column(db.String(500), nullable=False)
    temperature = db.Column(db.Float, default=0.0)
    humidity = db.Column(db.Float, default=0.0)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<WeatherAlert {self.alert_type} at {self.city}>"
