# ArogyaPulse - Smart AI-Enabled Preventive Healthcare Platform

ArogyaPulse integrates real-time disease alerts, AI-based health prediction, environmental monitoring (weather + water), hospital appointment booking, and emergency services into one unified system.

## Features

1. **Disease Outbreak Alert System** - Submit health reports, detect clusters, view alerts
2. **AI-Based Health Prediction** - ML model (Decision Tree) predicts disease from symptoms
3. **Weather-Based Health Alerts** - Weather data with health risk alerts
4. **Water Quality Monitoring** - pH, TDS, turbidity monitoring with safety alerts
5. **Hospital Appointment System** - Browse hospitals/doctors, book/cancel appointments
6. **Emergency Module** - Emergency contacts, nearest hospitals
7. **Eco Tips Module** - Health and environment tips

## Project Structure

```
ArogyaPulse/
├── app/
│   ├── __init__.py          # Flask app factory
│   ├── models.py            # SQLAlchemy database models
│   ├── ml_model.py          # ML prediction module
│   ├── weather_service.py   # Weather API service
│   ├── water_service.py     # Water quality service
│   ├── seed.py              # Database seed script
├── routes/
│   ├── __init__.py
│   ├── main.py              # Home page routes
│   ├── disease.py           # Disease alert routes
│   ├── health_prediction.py # AI prediction routes
│   ├── weather.py           # Weather alert routes
│   ├── water.py             # Water quality routes
│   ├── hospital.py          # Hospital/appointment routes
│   ├── emergency.py         # Emergency routes
│   ├── eco_tips.py          # Eco tips routes
├── templates/               # HTML templates
│   ├── base.html
│   ├── index.html
│   ├── disease/
│   ├── prediction/
│   ├── weather/
│   ├── water/
│   ├── hospital/
│   ├── emergency/
│   ├── eco/
├── static/
│   ├── css/style.css
│   ├── js/main.js
├── data/
│   ├── training_data.csv    # ML training dataset
├── config.py                # App configuration
├── run.py                   # Entry point
├── requirements.txt         # Python dependencies
└── README.md
```

## Setup & Run Instructions

### 1. Create a virtual environment (recommended)

```bash
python -m venv venv
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the application

```bash
python run.py
```

### 4. Open in browser

Navigate to **http://127.0.0.1:5000**

## Database

The app uses SQLite (auto-created as `arogya.db`). Sample data is seeded on first run:
- 10 hospitals across Indian cities
- 14 doctors with various specializations
- 5 disease alerts
- 4 water quality reports

## ML Model

- **Algorithm**: Decision Tree Classifier (scikit-learn)
- **Input**: Symptom checkboxes
- **Output**: Predicted disease + confidence + health suggestion
- **Training data**: 100+ symptom-disease records in `data/training_data.csv`
- The model is trained automatically on first prediction request

## Tech Stack

- **Backend**: Flask + Flask-SQLAlchemy
- **Database**: SQLite
- **ML**: scikit-learn, pandas, numpy
- **Frontend**: HTML/CSS (responsive, clean UI)
- **APIs**: Weather (mock), Water quality (mock)
