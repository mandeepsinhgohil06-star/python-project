"""
AI-Based Health Prediction Module

Uses a simple scikit-learn classifier trained on symptom data
to predict possible diseases and provide health suggestions.
"""

import os
import pandas as pd
import numpy as np
from sklearn.tree import DecisionTreeClassifier
from sklearn.preprocessing import MultiLabelBinarizer
import joblib

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
DATA_PATH = os.path.join(BASE_DIR, "..", "data", "training_data.csv")
MODEL_PATH = os.path.join(BASE_DIR, "..", "data", "model.joblib")
MLB_PATH = os.path.join(BASE_DIR, "..", "data", "mlb.joblib")

# Disease suggestions mapping
DISEASE_SUGGESTIONS = {
    "Common Cold": "Rest, stay hydrated, and take over-the-counter cold medicine. Consult a doctor if symptoms persist beyond 10 days.",
    "Flu": "Get plenty of rest, drink fluids, and consider antiviral medication. See a doctor if you have difficulty breathing.",
    "Dengue": "Seek immediate medical attention. Rest, drink fluids, and avoid aspirin. Monitor platelet count.",
    "Malaria": "Seek immediate medical attention. Antimalarial medication is essential. Rest and stay hydrated.",
    "Typhoid": "Consult a doctor for antibiotics. Maintain hygiene and drink clean water. Rest is essential.",
    "Pneumonia": "Seek medical attention immediately. Antibiotics may be needed. Rest and stay warm.",
    "Asthma": "Use your inhaler as prescribed. Avoid triggers like dust and cold air. Consult your doctor regularly.",
    "Food Poisoning": "Stay hydrated with ORS. Rest your stomach. Seek medical help if vomiting persists.",
    "Migraine": "Rest in a dark, quiet room. Take prescribed medication. Identify and avoid triggers.",
    "COVID-19": "Isolate yourself, monitor oxygen levels, stay hydrated. Seek medical help if breathing difficulty occurs.",
    "Cholera": "Seek immediate medical attention. Rehydration is critical. Drink ORS solution.",
    "Tuberculosis": "Consult a doctor immediately. Long-term antibiotic treatment is required. Maintain nutrition.",
    "Bronchitis": "Rest, stay hydrated, use humidifier. Consult doctor if cough persists more than 3 weeks.",
    "Sinusitis": "Use steam inhalation, stay hydrated, and take decongestants. See a doctor if symptoms last over 10 days.",
    "Chickenpox": "Rest, avoid scratching, use calamine lotion. Consult doctor for antiviral medication.",
    "Hepatitis A": "Rest, maintain hydration, avoid alcohol. Consult doctor for proper treatment.",
    "Conjunctivitis": "Use clean water to wash eyes, avoid touching. Consult doctor for antibiotic eye drops.",
    "Arthritis": "Gentle exercise, hot/cold compresses. Consult doctor for anti-inflammatory medication.",
    "Diabetes": "Monitor blood sugar, maintain diet, exercise regularly. Follow doctor's medication plan.",
    "Hypertension": "Reduce salt intake, exercise regularly, manage stress. Take prescribed medication.",
}

# All known symptoms used as features
ALL_SYMPTOMS = [
    "fever", "headache", "cough", "cold", "body_pain", "rash",
    "nausea", "vomiting", "diarrhea", "fatigue", "joint_pain",
    "chest_pain", "breathing_difficulty", "sore_throat", "chills",
    "sweating", "loss_of_appetite", "abdominal_pain", "muscle_pain",
    "dizziness", "runny_nose", "sneezing", "watery_eyes", "eye_redness",
    "skin_itching", "blisters", "yellowing_eyes", "dark_urine",
    "weight_loss", "frequent_urination", "increased_thirst",
    "back_pain", "stiffness", "swelling", "high_blood_pressure",
    "dehydration", "wheezing", "night_sweats", "blurred_vision",
    "discharge", "itching", "facial_pain", "sensitivity_to_light",
    "stomach_pain", "pain",
]


def train_model():
    """Train the disease prediction model from CSV data."""
    df = pd.read_csv(DATA_PATH)

    # Parse symptom strings into lists
    symptom_lists = df["symptoms"].apply(lambda x: [s.strip() for s in x.split(",")])

    # Binarize symptoms
    mlb = MultiLabelBinarizer(classes=ALL_SYMPTOMS)
    X = mlb.fit_transform(symptom_lists)
    y = df["disease"].values

    # Train Decision Tree classifier
    clf = DecisionTreeClassifier(max_depth=8, random_state=42)
    clf.fit(X, y)

    # Save model and binarizer
    os.makedirs(os.path.dirname(MODEL_PATH), exist_ok=True)
    joblib.dump(clf, MODEL_PATH)
    joblib.dump(mlb, MLB_PATH)

    return clf, mlb


def load_model():
    """Load trained model and binarizer, training if necessary."""
    if not os.path.exists(MODEL_PATH) or not os.path.exists(MLB_PATH):
        return train_model()
    clf = joblib.load(MODEL_PATH)
    mlb = joblib.load(MLB_PATH)
    return clf, mlb


def predict_disease(symptoms: list) -> dict:
    """
    Predict disease from a list of symptoms.

    Args:
        symptoms: List of symptom strings (e.g. ["fever", "headache", "cough"])

    Returns:
        Dict with predicted disease, confidence, and suggestion.
    """
    clf, mlb = load_model()

    # Binarize input symptoms
    X = mlb.transform([symptoms])

    # Predict
    prediction = clf.predict(X)[0]
    probabilities = clf.predict_proba(X)[0]
    classes = clf.classes_

    # Get confidence
    confidence = 0.0
    for cls, prob in zip(classes, probabilities):
        if cls == prediction:
            confidence = round(prob * 100, 2)
            break

    # Get top 3 predictions
    top_indices = np.argsort(probabilities)[-3:][::-1]
    top_predictions = []
    for idx in top_indices:
        if probabilities[idx] > 0:
            top_predictions.append({
                "disease": classes[idx],
                "confidence": round(probabilities[idx] * 100, 2),
            })

    suggestion = DISEASE_SUGGESTIONS.get(prediction, "Please consult a healthcare professional for proper diagnosis.")

    return {
        "predicted_disease": prediction,
        "confidence": confidence,
        "suggestion": suggestion,
        "top_predictions": top_predictions,
        "input_symptoms": symptoms,
    }
