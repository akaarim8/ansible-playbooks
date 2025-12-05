# 🐳 Project 02: Container Security

## What is Container Security?

**In simple terms:** Scanning Docker images for known vulnerabilities before deploying them. Think of it like a security check before letting code into production.

**Why it matters:**
- Container images contain OS packages and libraries
- These packages may have known security vulnerabilities
- Attackers can exploit these vulnerabilities
- Scanning finds them before hackers do

---

## 🎯 What You'll Learn

1. Scanning images with Trivy (free, easy to use)
2. Scanning with Docker Scout (built into Docker)
3. Scanning in CI/CD pipelines
4. Best practices for secure containers

---

## 📁 Project Files

```
02-container-security/
├── vulnerable/
│   └── Dockerfile         # Intentionally vulnerable image
├── secure/
│   └── Dockerfile         # Security-hardened image
├── scan-script.sh         # Scanning commands
└── README.md
```

---

## 🚀 Getting Started with Trivy

### Install Trivy

```bash
# On Ubuntu/Debian
sudo apt-get install wget apt-transport-https gnupg lsb-release
wget -qO - https://aquasecurity.github.io/trivy-repo/deb/public.key | sudo apt-key add -
echo deb https://aquasecurity.github.io/trivy-repo/deb $(lsb_release -sc) main | sudo tee -a /etc/apt/sources.list.d/trivy.list
sudo apt-get update
sudo apt-get install trivy

# Or with Docker (no installation needed)
docker run aquasec/trivy --version
```

### Scan an Image

```bash
# Scan any Docker image
trivy image nginx:latest

# Scan with only high/critical vulnerabilities
trivy image --severity HIGH,CRITICAL nginx:latest

# Scan and fail if vulnerabilities found (for CI/CD)
trivy image --exit-code 1 --severity CRITICAL nginx:latest

# Output as JSON
trivy image --format json -o results.json nginx:latest
```

---

## 🔍 Understanding Trivy Output

```
nginx:latest (debian 12.2)
Total: 142 (UNKNOWN: 1, LOW: 82, MEDIUM: 48, HIGH: 10, CRITICAL: 1)

┌──────────────┬────────────────┬──────────┬─────────────────────────────────────┐
│   Library    │ Vulnerability  │ Severity │           Fixed Version             │
├──────────────┼────────────────┼──────────┼─────────────────────────────────────┤
│ libssl3      │ CVE-2023-XXXXX │ CRITICAL │ 3.0.11-1~deb12u2                    │
└──────────────┴────────────────┴──────────┴─────────────────────────────────────┘
```

**What this means:**
- **Library:** The vulnerable package
- **Vulnerability:** CVE identifier (searchable)
- **Severity:** How bad it is (CRITICAL > HIGH > MEDIUM > LOW)
- **Fixed Version:** Update to this version to fix it

---

## 🛡️ Best Practices for Secure Containers

### 1. Use Minimal Base Images

```dockerfile
# ❌ Bad - Full OS with lots of packages
FROM ubuntu:latest

# ✅ Good - Minimal image
FROM alpine:3.18

# ✅ Better - Distroless (no shell, no package manager)
FROM gcr.io/distroless/python3-debian12
```

### 2. Don't Run as Root

```dockerfile
# ❌ Bad - Running as root
FROM python:3.11-slim
COPY app.py /app/
CMD ["python", "/app/app.py"]

# ✅ Good - Create and use non-root user
FROM python:3.11-slim
RUN useradd -m appuser
USER appuser
COPY --chown=appuser:appuser app.py /app/
CMD ["python", "/app/app.py"]
```

### 3. Pin Versions

```dockerfile
# ❌ Bad - Latest can change and break things
FROM python:latest
RUN pip install flask

# ✅ Good - Pinned versions
FROM python:3.11.6-slim-bookworm
RUN pip install flask==3.0.0
```

### 4. Multi-stage Builds

```dockerfile
# Build stage - has build tools
FROM python:3.11 AS builder
WORKDIR /app
COPY requirements.txt .
RUN pip install --user -r requirements.txt

# Production stage - minimal
FROM python:3.11-slim
COPY --from=builder /root/.local /root/.local
COPY app.py /app/
CMD ["python", "/app/app.py"]
```

---

## 📊 Comparison: Vulnerable vs Secure

| Aspect | Vulnerable | Secure |
|--------|------------|--------|
| Base Image | `ubuntu:latest` | `python:3.11-slim` |
| User | root | non-root |
| Packages | Full OS | Minimal |
| Versions | Latest | Pinned |
| Build | Single stage | Multi-stage |
| Vulnerabilities | 142 | 12 |

---

## ✅ Success Checklist

- [ ] Trivy is installed
- [ ] Can scan Docker images
- [ ] Understand severity levels
- [ ] Know how to fix vulnerabilities
- [ ] Using security best practices

---

## 🎓 What You Learned

1. **Trivy** - Free vulnerability scanner
2. **CVE** - Common Vulnerabilities and Exposures
3. **Severity levels** - CRITICAL to LOW
4. **Base images** - Use minimal images
5. **Non-root user** - Don't run as root

---

## 🔜 Next Steps

Move on to **Project 03: SAST Scanning** to scan your code for security issues!
