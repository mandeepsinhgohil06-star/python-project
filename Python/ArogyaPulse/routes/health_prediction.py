"""
AI-Based Health Prediction Routes

- Input symptoms
- Get predicted disease + suggestion
"""

from flask import Blueprint, render_template, request, flash
from app.ml_model import predict_disease, ALL_SYMPTOMS

prediction_bp = Blueprint("prediction", __name__)


@prediction_bp.route("/predict", methods=["GET", "POST"])
def predict():
    """Predict disease from user-selected symptoms."""
    if request.method == "POST":
        selected_symptoms = request.form.getlist("symptoms")

        if not selected_symptoms:
            flash("Please select at least one symptom.", "error")
            return render_template("prediction/predict.html", symptoms=ALL_SYMPTOMS)

        result = predict_disease(selected_symptoms)
        return render_template(
            "prediction/predict.html",
            symptoms=ALL_SYMPTOMS,
            result=result,
            selected=selected_symptoms,
        )

    return render_template("prediction/predict.html", symptoms=ALL_SYMPTOMS)
