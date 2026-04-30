from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from config import Config

db = SQLAlchemy()


def create_app():
    app = Flask(
        __name__,
        template_folder="../templates",
        static_folder="../static",
    )
    app.config.from_object(Config)

    db.init_app(app)

    # Register blueprints
    from routes.main import main_bp
    from routes.disease import disease_bp
    from routes.health_prediction import prediction_bp
    from routes.weather import weather_bp
    from routes.water import water_bp
    from routes.hospital import hospital_bp
    from routes.emergency import emergency_bp
    from routes.eco_tips import eco_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(disease_bp, url_prefix="/disease")
    app.register_blueprint(prediction_bp, url_prefix="/prediction")
    app.register_blueprint(weather_bp, url_prefix="/weather")
    app.register_blueprint(water_bp, url_prefix="/water")
    app.register_blueprint(hospital_bp, url_prefix="/hospital")
    app.register_blueprint(emergency_bp, url_prefix="/emergency")
    app.register_blueprint(eco_bp, url_prefix="/eco")

    # Create tables inside app context
    with app.app_context():
        db.create_all()
        # Seed sample data on first run
        from app.seed import seed_database
        seed_database()

    return app
