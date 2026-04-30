"""
ArogyaPulse - Smart AI-Enabled Preventive Healthcare Platform

Entry point for the application.
Run this file to start the development server.
"""

from app import create_app

app = create_app()

if __name__ == "__main__":
    print("=" * 50)
    print("  ArogyaPulse - Smart Preventive Healthcare")
    print("  Starting development server...")
    print("  Open http://127.0.0.1:5000 in your browser")
    print("=" * 50)
    app.run(debug=True, port=5000)
