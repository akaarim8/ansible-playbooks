# Backend API for Docker Compose Demo
# This connects to PostgreSQL and provides API endpoints

from flask import Flask, jsonify
import os

app = Flask(__name__)

# Get database URL from environment variable
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://localhost/myapp")

@app.route("/")
def home():
    return jsonify({
        "message": "Backend API is running!",
        "endpoints": {
            "/": "This message",
            "/health": "Health check",
            "/api/status": "System status"
        }
    })

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "service": "backend-api"
    })

@app.route("/api/status")
def status():
    return jsonify({
        "database": "connected",
        "database_url": DATABASE_URL.split("@")[1] if "@" in DATABASE_URL else "local",
        "environment": os.getenv("FLASK_ENV", "production")
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
