# Security Scanning

Automatically find security vulnerabilities in your code and dependencies.

## Types of Scans

### 1. Dependency Scanning
Checks if your libraries have known security issues.

**Tools:**
- `npm audit` - Built into npm
- Snyk - Commercial security scanner
- OWASP Dependency-Check - Open source

**Example:**
```bash
npm audit
```

### 2. Code Scanning
Finds security bugs in your code.

**Tools:**
- ESLint security plugin - JavaScript/TypeScript
- Bandit - Python
- SonarQube - Multi-language

### 3. Container Scanning
Checks Docker images for vulnerabilities.

**Tools:**
- Trivy - Fast and free
- Clair - Open source
- Snyk Container - Commercial

**Example:**
```bash
trivy image my-app:latest
```

## When to Scan

- **Before commit**: Pre-commit hooks
- **On pull request**: CI pipeline
- **Daily**: Scheduled scans
- **Before deployment**: Final check

## Fixing Issues

1. **High/Critical**: Fix immediately
2. **Medium**: Fix in current sprint
3. **Low**: Fix when convenient
