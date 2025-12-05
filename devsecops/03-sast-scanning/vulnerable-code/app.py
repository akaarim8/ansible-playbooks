# ⚠️ VULNERABLE CODE - For learning purposes only!
# This file contains intentional security vulnerabilities
# Run: semgrep --config auto . OR bandit -r .

import os
import pickle
import subprocess
import sqlite3
from flask import Flask, request

app = Flask(__name__)

# ❌ VULNERABILITY 1: Hardcoded credentials
DATABASE_PASSWORD = "supersecret123"
API_KEY = "sk-1234567890abcdef"

# ❌ VULNERABILITY 2: Hardcoded secret key
app.secret_key = "my-secret-key-12345"


@app.route("/user")
def get_user():
    # ❌ VULNERABILITY 3: SQL Injection
    user_id = request.args.get("id")
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()
    
    # User input directly in SQL query - DANGEROUS!
    query = f"SELECT * FROM users WHERE id = {user_id}"
    cursor.execute(query)
    return str(cursor.fetchall())


@app.route("/run")
def run_command():
    # ❌ VULNERABILITY 4: Command Injection
    hostname = request.args.get("host")
    
    # User input directly in shell command - DANGEROUS!
    result = os.system(f"ping -c 1 {hostname}")
    return f"Result: {result}"


@app.route("/load")
def load_data():
    # ❌ VULNERABILITY 5: Insecure Deserialization
    data = request.args.get("data")
    
    # pickle with untrusted data - DANGEROUS!
    obj = pickle.loads(data.encode())
    return str(obj)


@app.route("/download")
def download():
    # ❌ VULNERABILITY 6: Path Traversal
    filename = request.args.get("file")
    
    # User can access any file on the system!
    with open(f"/uploads/{filename}", "r") as f:
        return f.read()


@app.route("/exec")
def execute():
    # ❌ VULNERABILITY 7: Code Injection
    code = request.args.get("code")
    
    # Executing user-provided code - EXTREMELY DANGEROUS!
    result = eval(code)
    return str(result)


@app.route("/search")
def search():
    # ❌ VULNERABILITY 8: XSS (Cross-Site Scripting)
    query = request.args.get("q")
    
    # User input directly in HTML - DANGEROUS!
    return f"<html><body>Search results for: {query}</body></html>"


if __name__ == "__main__":
    # ❌ VULNERABILITY 9: Debug mode in production
    app.run(debug=True, host="0.0.0.0")
