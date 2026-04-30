"""
Seed script to populate the database with sample data on first run.
"""

from app import db
from app.models import Hospital, Doctor, WaterQualityReport, DiseaseAlert
import random


def seed_database():
    """Insert sample data if tables are empty."""
    # Only seed if no hospitals exist
    if Hospital.query.first() is not None:
        return

    # Sample hospitals
    hospitals_data = [
        {"name": "AIIMS Delhi", "address": "Ansari Nagar, New Delhi", "phone": "+91-11-26588500",
         "city": "Delhi", "latitude": 28.5672, "longitude": 77.2090, "is_emergency": True},
        {"name": "Apollo Hospital", "address": "Sarita Vihar, Delhi Mathura Road, New Delhi",
         "phone": "+91-11-26925858", "city": "Delhi", "latitude": 28.5306, "longitude": 77.2700, "is_emergency": True},
        {"name": "Fortis Hospital", "address": "Vasant Kunj, New Delhi", "phone": "+91-11-42776222",
         "city": "Delhi", "latitude": 28.5100, "longitude": 77.1500, "is_emergency": True},
        {"name": "KEM Hospital", "address": "Acharya Donde Marg, Parel, Mumbai",
         "phone": "+91-22-24131212", "city": "Mumbai", "latitude": 19.0030, "longitude": 72.8415, "is_emergency": True},
        {"name": "Tata Memorial Hospital", "address": "Dr. E Borges Marg, Parel, Mumbai",
         "phone": "+91-22-24177000", "city": "Mumbai", "latitude": 19.0020, "longitude": 72.8400, "is_emergency": True},
        {"name": "NIMHANS", "address": "Hosur Road, Bangalore", "phone": "+91-80-26995000",
         "city": "Bangalore", "latitude": 12.9416, "longitude": 77.5650, "is_emergency": True},
        {"name": "Manipal Hospital", "address": "Old Airport Road, Bangalore",
         "phone": "+91-80-25024444", "city": "Bangalore", "latitude": 12.9550, "longitude": 77.6400, "is_emergency": True},
        {"name": "CMC Vellore", "address": "Ida Scudder Road, Vellore", "phone": "+91-416-2281000",
         "city": "Vellore", "latitude": 12.9200, "longitude": 79.1300, "is_emergency": True},
        {"name": "PGIMER Chandigarh", "address": "Sector 12, Chandigarh", "phone": "+91-172-2747585",
         "city": "Chandigarh", "latitude": 30.7460, "longitude": 76.7850, "is_emergency": True},
        {"name": "Kolkata Medical College", "address": "88 College Street, Kolkata",
         "phone": "+91-33-22413200", "city": "Kolkata", "latitude": 22.5726, "longitude": 88.3639, "is_emergency": True},
    ]

    for h in hospitals_data:
        hospital = Hospital(**h)
        db.session.add(hospital)
    db.session.commit()

    # Sample doctors
    doctors_data = [
        {"name": "Dr. Rajesh Sharma", "specialization": "General Medicine", "hospital_id": 1, "available": True},
        {"name": "Dr. Priya Singh", "specialization": "Pulmonology", "hospital_id": 1, "available": True},
        {"name": "Dr. Anil Kumar", "specialization": "Cardiology", "hospital_id": 2, "available": True},
        {"name": "Dr. Meera Patel", "specialization": "Dermatology", "hospital_id": 2, "available": True},
        {"name": "Dr. Suresh Reddy", "specialization": "Neurology", "hospital_id": 3, "available": True},
        {"name": "Dr. Kavitha Nair", "specialization": "Pediatrics", "hospital_id": 3, "available": True},
        {"name": "Dr. Amit Desai", "specialization": "Gastroenterology", "hospital_id": 4, "available": True},
        {"name": "Dr. Sneha Joshi", "specialization": "General Medicine", "hospital_id": 5, "available": True},
        {"name": "Dr. Vikram Rao", "specialization": "Orthopedics", "hospital_id": 6, "available": True},
        {"name": "Dr. Lakshmi Iyer", "specialization": "Oncology", "hospital_id": 7, "available": True},
        {"name": "Dr. Ravi Menon", "specialization": "Psychiatry", "hospital_id": 8, "available": True},
        {"name": "Dr. Deepa Gupta", "specialization": "General Medicine", "hospital_id": 9, "available": True},
        {"name": "Dr. Sanjay Das", "specialization": "ENT", "hospital_id": 10, "available": True},
        {"name": "Dr. Nisha Kapoor", "specialization": "Ophthalmology", "hospital_id": 4, "available": False},
    ]

    for d in doctors_data:
        doctor = Doctor(**d)
        db.session.add(doctor)
    db.session.commit()

    # Sample disease alerts
    alerts_data = [
        {"disease_name": "Dengue", "location": "Delhi", "severity": "high", "report_count": 25},
        {"disease_name": "Malaria", "location": "Mumbai", "severity": "medium", "report_count": 12},
        {"disease_name": "Cholera", "location": "Kolkata", "severity": "high", "report_count": 18},
        {"disease_name": "Common Cold", "location": "Bangalore", "severity": "low", "report_count": 45},
        {"disease_name": "Flu", "location": "Chennai", "severity": "medium", "report_count": 30},
    ]

    for a in alerts_data:
        alert = DiseaseAlert(**a)
        db.session.add(alert)
    db.session.commit()

    # Sample water quality reports
    water_data = [
        {"location": "Delhi", "ph": 7.2, "tds": 420, "turbidity": 3.5, "is_safe": True},
        {"location": "Mumbai", "ph": 6.8, "tds": 350, "turbidity": 2.8, "is_safe": True},
        {"location": "Chennai", "ph": 8.1, "tds": 600, "turbidity": 6.2, "is_safe": False},
        {"location": "Kolkata", "ph": 6.3, "tds": 480, "turbidity": 4.8, "is_safe": False},
    ]

    for w in water_data:
        report = WaterQualityReport(**w)
        db.session.add(report)
    db.session.commit()

    print("Database seeded with sample data.")
