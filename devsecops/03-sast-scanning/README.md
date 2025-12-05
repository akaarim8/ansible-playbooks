# 🔍 Project 03: SAST (Static Application Security Testing)

## What is SAST?

**In simple terms:** Scanning your source code to find security vulnerabilities BEFORE the code runs. Like spell-check, but for security bugs!

**What SAST finds:**
- SQL injection vulnerabilities
- Cross-site scripting (XSS)
- Hardcoded passwords
- Insecure cryptography
- Command injection
- And many more...

---

## 🎯 What You'll Learn

1. Using Semgrep (language-agnostic, easy rules)
2. Using Bandit (Python-specific)
3. Integrating SAST into CI/CD
4. Understanding and fixing findings

---

## 📁 Project Files

```
03-sast-scanning/
├── vulnerable-code/
│   └── app.py              # Code with security issues
├── fixed-code/
│   └── app.py              # Same code, fixed
├── semgrep.yml             # Semgrep rules
├── .github/
│   └── workflows/
│       └── sast.yml        # GitHub Actions workflow
└── README.md
```

---

## 🚀 Getting Started with Semgrep

### Install Semgrep

```bash
# Install with pip
pip install semgrep

# Or with Docker
docker run --rm -v "${PWD}:/src" returntocorp/semgrep semgrep --config auto /src
```

### Run a Scan

```bash
# Scan with auto-detected rules
semgrep --config auto .

# Scan with specific rule sets
semgrep --config p/security-audit .

# Scan with OWASP Top 10 rules
semgrep --config p/owasp-top-ten .

# Output as JSON
semgrep --config auto --json -o results.json .
```

---

## 🚀 Getting Started with Bandit (Python)

### Install Bandit

```bash
pip install bandit
```

### Run a Scan

```bash
# Scan a directory
bandit -r ./your-code/

# Scan with specific severity
bandit -r ./your-code/ -ll  # Only medium and above

# Output as JSON
bandit -r ./your-code/ -f json -o bandit-results.json
```

---

## 🔍 Common Security Issues Found

### 1. SQL Injection

```python
# ❌ VULNERABLE - User input directly in query
query = f"SELECT * FROM users WHERE id = {user_id}"
cursor.execute(query)

# ✅ FIXED - Use parameterized queries
query = "SELECT * FROM users WHERE id = ?"
cursor.execute(query, (user_id,))
```

### 2. Hardcoded Secrets

```python
# ❌ VULNERABLE - Password in code
password = "supersecret123"
api_key = "sk-1234567890abcdef"

# ✅ FIXED - Use environment variables
password = os.getenv("DATABASE_PASSWORD")
api_key = os.getenv("API_KEY")
```

### 3. Command Injection

```python
# ❌ VULNERABLE - User input in shell command
os.system(f"ping {user_input}")

# ✅ FIXED - Use subprocess with list
import subprocess
subprocess.run(["ping", "-c", "1", user_input], shell=False)
```

### 4. Insecure Deserialization

```python
# ❌ VULNERABLE - pickle with untrusted data
import pickle
data = pickle.loads(user_data)

# ✅ FIXED - Use safe formats like JSON
import json
data = json.loads(user_data)
```

---

## 📊 Understanding Severity Levels

| Level | Description | Action |
|-------|-------------|--------|
| **ERROR** | Critical security flaw | Fix immediately |
| **WARNING** | Likely security issue | Review and fix |
| **INFO** | Potential issue | Review when possible |

---

## 🛠️ Integrating into CI/CD

Add to your GitHub Actions:

```yaml
name: Security Scan

on: [push, pull_request]

jobs:
  sast:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - name: Run Semgrep
        uses: returntocorp/semgrep-action@v1
        with:
          config: p/security-audit
```

---

## ✅ Success Checklist

- [ ] Semgrep or Bandit installed
- [ ] Can scan your code
- [ ] Understand severity levels
- [ ] Know how to fix common issues
- [ ] Integrated into CI/CD

---

## 🎓 What You Learned

1. **SAST** - Static security analysis
2. **Semgrep** - Language-agnostic scanner
3. **Bandit** - Python security scanner
4. **Common vulnerabilities** - SQL injection, XSS, etc.
5. **CI/CD integration** - Automatic scanning

---

## 🔜 Next Steps

Move on to **Project 04: Dependency Scanning** to find vulnerable packages!
