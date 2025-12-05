# ✅ SECURE CODE - Vulnerabilities fixed!
# This file shows the proper way to handle the same functionality

import os
import json
import subprocess
import sqlite3
from pathlib import Path
from flask import Flask, request, escape

app = Flask(__name__)

# ✅ FIX 1: Get credentials from environment variables
DATABASE_PASSWORD = os.getenv("DATABASE_PASSWORD")
API_KEY = os.getenv("API_KEY")

# ✅ FIX 2: Get secret key from environment
app.secret_key = os.getenv("FLASK_SECRET_KEY", os.urandom(32))


@app.route("/user")
def get_user():
    # ✅ FIX 3: Parameterized queries prevent SQL injection
    user_id = request.args.get("id")
    
    # Validate input
    if not user_id or not user_id.isdigit():
        return "Invalid user ID", 400
    
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()
    
    # Use parameterized query
    query = "SELECT * FROM users WHERE id = ?"
    cursor.execute(query, (user_id,))
    return str(cursor.fetchall())


@app.route("/run")
def run_command():
    # ✅ FIX 4: Use subprocess with list arguments, validate input
    hostname = request.args.get("host")
    
    # Validate hostname format (basic example)
    if not hostname or not hostname.replace(".", "").replace("-", "").isalnum():
        return "Invalid hostname", 400
    
    # Use list arguments - no shell injection possible
    try:
        result = subprocess.run(
            ["ping", "-c", "1", hostname],
            capture_output=True,
            text=True,
            timeout=5
        )
        return f"Result: {result.stdout}"
    except subprocess.TimeoutExpired:
        return "Timeout", 408


@app.route("/load")
def load_data():
    # ✅ FIX 5: Use JSON instead of pickle
    data = request.args.get("data")
    
    try:
        # JSON is safe to parse from untrusted sources
        obj = json.loads(data)
        return str(obj)
    except json.JSONDecodeError:
        return "Invalid JSON", 400


@app.route("/download")
def download():
    # ✅ FIX 6: Validate path and prevent traversal
    filename = request.args.get("file")
    
    if not filename:
        return "No file specified", 400
    
    # Get the real path and check it's within allowed directory
    base_path = Path("/uploads").resolve()
    file_path = (base_path / filename).resolve()
    
    # Ensure the resolved path is within the base directory
    if not str(file_path).startswith(str(base_path)):
        return "Access denied", 403
    
    if not file_path.exists():
        return "File not found", 404
    
    with open(file_path, "r") as f:
        return f.read()


@app.route("/exec")
def execute():
    # ✅ FIX 7: Never execute user code! 
    # Provide specific safe operations instead
    operation = request.args.get("op")
    value = request.args.get("value")
    
    # Only allow specific, safe operations
    allowed_operations = {
        "upper": lambda x: x.upper(),
        "lower": lambda x: x.lower(),
        "reverse": lambda x: x[::-1]
    }
    
    if operation not in allowed_operations:
        return "Invalid operation", 400
    
    result = allowed_operations[operation](value)
    return str(result)


@app.route("/search")
def search():
    # ✅ FIX 8: Escape HTML to prevent XSS
    query = request.args.get("q", "")
    
    # Escape user input before inserting into HTML
    safe_query = escape(query)
    
    return f"<html><body>Search results for: {safe_query}</body></html>"


if __name__ == "__main__":
    # ✅ FIX 9: Disable debug in production
    debug_mode = os.getenv("FLASK_DEBUG", "false").lower() == "true"
    app.run(debug=debug_mode, host="0.0.0.0")
