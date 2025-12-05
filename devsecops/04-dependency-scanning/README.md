# 📦 Project 04: Dependency Scanning

## What is Dependency Scanning?

**In simple terms:** Checking if the packages/libraries your code uses have known security vulnerabilities.

**Why it matters:**
- Your code might be secure, but...
- You use libraries written by others
- Those libraries might have security bugs
- Attackers exploit these known vulnerabilities

---

## 🎯 What You'll Learn

1. Using pip-audit (Python)
2. Using npm audit (JavaScript)
3. Using Trivy for dependency scanning
4. GitHub Dependabot
5. Integrating into CI/CD

---

## 📁 Project Files

```
04-dependency-scanning/
├── python-example/
│   ├── requirements.txt      # Has vulnerable packages
│   └── requirements-safe.txt # Updated packages
├── node-example/
│   └── package.json          # Node.js dependencies
├── scan-dependencies.sh      # Scanning script
└── README.md
```

---

## 🚀 Python: Using pip-audit

### Install pip-audit

```bash
pip install pip-audit
```

### Scan Your Dependencies

```bash
# Scan installed packages
pip-audit

# Scan a requirements file
pip-audit -r requirements.txt

# Output as JSON
pip-audit -r requirements.txt -f json

# Fix vulnerabilities automatically
pip-audit -r requirements.txt --fix
```

### Example Output

```
Found 2 known vulnerabilities in 2 packages

Name     Version  ID             Fix Versions
-------  -------  -------------  ------------
flask    1.0.2    CVE-2019-XXXX  1.0.4,2.0.0
django   2.2.0    CVE-2020-XXXX  2.2.28,3.2.13
```

---

## 🚀 JavaScript: Using npm audit

```bash
# Scan dependencies
npm audit

# See detailed report
npm audit --json

# Fix vulnerabilities automatically
npm audit fix

# Fix even if it requires major updates
npm audit fix --force
```

---

## 🚀 Universal: Using Trivy

Trivy can scan dependencies in any language!

```bash
# Scan a directory
trivy fs /path/to/project

# Scan specific file
trivy fs --scanners vuln requirements.txt

# Only show high/critical
trivy fs --severity HIGH,CRITICAL .
```

---

## 🤖 GitHub Dependabot

Dependabot automatically:
1. Checks for vulnerable dependencies
2. Opens pull requests to update them
3. Keeps dependencies up to date

### Enable Dependabot

Create `.github/dependabot.yml`:

```yaml
version: 2
updates:
  # Python pip
  - package-ecosystem: "pip"
    directory: "/"
    schedule:
      interval: "weekly"
    open-pull-requests-limit: 10

  # npm (JavaScript/Node.js)
  - package-ecosystem: "npm"
    directory: "/"
    schedule:
      interval: "weekly"

  # Docker
  - package-ecosystem: "docker"
    directory: "/"
    schedule:
      interval: "weekly"

  # GitHub Actions
  - package-ecosystem: "github-actions"
    directory: "/"
    schedule:
      interval: "weekly"
```

---

## 📋 Best Practices

### 1. Pin Your Dependencies

```txt
# ❌ Bad - version can change
flask

# ✅ Good - exact version
flask==3.0.0

# ✅ Also good - compatible versions
flask>=3.0.0,<4.0.0
```

### 2. Update Regularly

```bash
# Check for updates
pip list --outdated

# Update a specific package
pip install --upgrade flask

# Update all packages (be careful!)
pip install --upgrade -r requirements.txt
```

### 3. Use Lock Files

```bash
# Python - pip-tools
pip install pip-tools
pip-compile requirements.in   # Creates requirements.txt with exact versions

# Node.js
npm install                    # Creates package-lock.json
```

---

## 🔄 CI/CD Integration

Add to your GitHub Actions:

```yaml
name: Dependency Scan

on: [push, pull_request]

jobs:
  scan:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.11'
      
      - name: Install dependencies
        run: pip install pip-audit
      
      - name: Run pip-audit
        run: pip-audit -r requirements.txt
```

---

## ✅ Success Checklist

- [ ] pip-audit or npm audit installed
- [ ] Can scan dependencies
- [ ] Understand vulnerability reports
- [ ] Dependabot enabled
- [ ] Integrated into CI/CD

---

## 🎓 What You Learned

1. **pip-audit** - Python dependency scanner
2. **npm audit** - JavaScript dependency scanner
3. **Trivy** - Universal scanner
4. **Dependabot** - Automatic updates
5. **Lock files** - Reproducible dependencies

---

## 🔜 Next Steps

Move on to **Project 05: Security Pipeline** to put it all together!
