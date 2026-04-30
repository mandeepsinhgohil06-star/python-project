"""
Hospital Appointment System Routes

- View hospitals and doctors
- Book, cancel, view appointments
"""

from flask import Blueprint, render_template, request, redirect, url_for, flash
from app import db
from app.models import Hospital, Doctor, Appointment

hospital_bp = Blueprint("hospital", __name__)


@hospital_bp.route("/hospitals")
def hospitals():
    """List all hospitals."""
    all_hospitals = Hospital.query.all()
    return render_template("hospital/hospitals.html", hospitals=all_hospitals)


@hospital_bp.route("/doctors")
def doctors():
    """List all doctors, optionally filtered by hospital."""
    hospital_id = request.args.get("hospital_id", type=int)
    if hospital_id:
        all_doctors = Doctor.query.filter_by(hospital_id=hospital_id).all()
        selected_hospital = Hospital.query.get(hospital_id)
    else:
        all_doctors = Doctor.query.all()
        selected_hospital = None

    all_hospitals = Hospital.query.all()
    return render_template(
        "hospital/doctors.html",
        doctors=all_doctors,
        hospitals=all_hospitals,
        selected_hospital=selected_hospital,
    )


@hospital_bp.route("/book", methods=["GET", "POST"])
def book():
    """Book an appointment with a doctor."""
    if request.method == "POST":
        patient_name = request.form.get("patient_name", "").strip()
        patient_phone = request.form.get("patient_phone", "").strip()
        doctor_id = request.form.get("doctor_id", type=int)
        date = request.form.get("date", "").strip()
        time = request.form.get("time", "").strip()
        notes = request.form.get("notes", "").strip()

        if not all([patient_name, patient_phone, doctor_id, date, time]):
            flash("All required fields must be filled.", "error")
            return redirect(url_for("hospital.book"))

        # Check if doctor exists and is available
        doctor = Doctor.query.get(doctor_id)
        if not doctor:
            flash("Invalid doctor selected.", "error")
            return redirect(url_for("hospital.book"))

        if not doctor.available:
            flash("This doctor is not available right now.", "error")
            return redirect(url_for("hospital.book"))

        appointment = Appointment(
            patient_name=patient_name,
            patient_phone=patient_phone,
            doctor_id=doctor_id,
            date=date,
            time=time,
            notes=notes,
        )
        db.session.add(appointment)
        db.session.commit()

        flash(f"Appointment booked with {doctor.name} on {date} at {time}!", "success")
        return redirect(url_for("hospital.appointments"))

    # GET: show booking form
    all_doctors = Doctor.query.filter_by(available=True).all()
    all_hospitals = Hospital.query.all()
    return render_template(
        "hospital/book.html",
        doctors=all_doctors,
        hospitals=all_hospitals,
    )


@hospital_bp.route("/appointments")
def appointments():
    """View all appointments."""
    all_appointments = Appointment.query.order_by(Appointment.timestamp.desc()).all()
    return render_template("hospital/appointments.html", appointments=all_appointments)


@hospital_bp.route("/cancel/<int:appointment_id>")
def cancel_appointment(appointment_id):
    """Cancel an appointment."""
    appointment = Appointment.query.get_or_404(appointment_id)
    if appointment.status == "cancelled":
        flash("Appointment is already cancelled.", "warning")
    else:
        appointment.status = "cancelled"
        db.session.commit()
        flash("Appointment cancelled successfully.", "success")
    return redirect(url_for("hospital.appointments"))
