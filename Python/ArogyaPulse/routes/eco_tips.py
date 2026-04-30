"""
Eco Tips Module Routes

- Show health and environment tips
"""

from flask import Blueprint, render_template
import random

eco_bp = Blueprint("eco", __name__)

# Health and environment tips
ECO_TIPS = [
    {
        "category": "Air Quality",
        "tips": [
            "Check AQI before outdoor exercise. Avoid exercising when AQI is above 100.",
            "Keep indoor plants like aloe vera and spider plants to improve air quality.",
            "Use masks (N95) on high pollution days.",
            "Avoid burning leaves or waste; it releases harmful particulates.",
        ],
    },
    {
        "category": "Water Conservation",
        "tips": [
            "Turn off taps while brushing teeth to save up to 12 liters per minute.",
            "Use a bucket instead of a hose for washing vehicles.",
            "Collect rainwater for gardening purposes.",
            "Fix leaking taps immediately – a drip wastes 20 liters per day.",
        ],
    },
    {
        "category": "Disease Prevention",
        "tips": [
            "Wash hands frequently with soap for at least 20 seconds.",
            "Get vaccinated on schedule – prevention is better than cure.",
            "Use mosquito nets and repellent to prevent dengue and malaria.",
            "Drink only purified or boiled water to prevent waterborne diseases.",
        ],
    },
    {
        "category": "Nutrition & Diet",
        "tips": [
            "Eat seasonal fruits and vegetables for optimal nutrition.",
            "Reduce sugar and salt intake to prevent diabetes and hypertension.",
            "Stay hydrated – drink at least 8 glasses of water daily.",
            "Include protein in every meal for muscle health.",
        ],
    },
    {
        "category": "Mental Health",
        "tips": [
            "Practice 10 minutes of meditation daily to reduce stress.",
            "Maintain a regular sleep schedule of 7-8 hours.",
            "Stay socially connected – talk to friends and family regularly.",
            "Limit screen time before bed to improve sleep quality.",
        ],
    },
    {
        "category": "Fitness",
        "tips": [
            "Walk at least 10,000 steps daily for cardiovascular health.",
            "Do stretching exercises in the morning to improve flexibility.",
            "Take breaks every 30 minutes if you sit at a desk all day.",
            "Include both cardio and strength training in your routine.",
        ],
    },
    {
        "category": "Environmental Protection",
        "tips": [
            "Use reusable bags instead of plastic bags.",
            "Segregate waste into wet and dry categories for proper disposal.",
            "Use public transport or carpool to reduce carbon emissions.",
            "Plant trees – they absorb CO2 and provide oxygen.",
        ],
    },
    {
        "category": "Heat & Sun Safety",
        "tips": [
            "Apply sunscreen (SPF 30+) before going outdoors.",
            "Wear light-colored, loose cotton clothing in summer.",
            "Avoid direct sunlight between 11 AM and 3 PM.",
            "Carry an umbrella and water bottle during heat waves.",
        ],
    },
]


@eco_bp.route("/tips")
def tips():
    """Display health and environment tips."""
    # Randomly shuffle tips for variety
    all_tips = list(ECO_TIPS)
    random.shuffle(all_tips)
    return render_template("eco/tips.html", tip_categories=all_tips)
