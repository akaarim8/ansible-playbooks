# Security Scanning Pipeline

## Overview
Automated security scanning pipeline that integrates multiple security tools to find vulnerabilities in code, dependencies, containers, and infrastructure.

## What This Project Does
This is like having a security guard that automatically checks your code for potential problems before it goes live. It scans everything - your code, the libraries you use, your Docker containers, and even your cloud setup.

## Security Scanning Tools
- **Trivy**: Scans containers and filesystems for vulnerabilities
- **OWASP Dependency-Check**: Finds vulnerable dependencies
- **Semgrep**: Static code analysis (SAST)
- **GitLeaks**: Detects secrets in code
- **Checkov**: Infrastructure as Code security
- **Snyk**: Comprehensive vulnerability scanning
- **Bandit**: Python security linter

## Pipeline Stages
1. **Secret Detection**: Find hardcoded passwords, API keys
2. **Dependency Scanning**: Check libraries for known vulnerabilities
3. **SAST**: Analyze source code for security issues
4. **Container Scanning**: Scan Docker images
5. **IaC Scanning**: Check Terraform/CloudFormation
6. **License Compliance**: Verify open source licenses
7. **Report Generation**: Create security reports

## Prerequisites
- Docker installed
- Git repository with your code

## Project Structure
```
├── .github/
│   └── workflows/
│       └── security-scan.yml     # GitHub Actions workflow
├── docker-compose.yml             # Run all scanners locally
├── scripts/
│   ├── scan-secrets.sh
│   ├── scan-dependencies.sh
│   ├── scan-code.sh
│   ├── scan-containers.sh
│   └── scan-iac.sh
├── configs/
│   ├── trivy.yaml
│   ├── semgrep-rules.yml
│   └── checkov.yaml
└── reports/                       # Generated security reports
```

## Quick Start

### Run All Security Scans Locally
```bash
cd /workspace/devsecops-projects/01-security-scanning-pipeline
./scripts/run-all-scans.sh
```

### Run Individual Scans

**1. Secret Scanning**
```bash
./scripts/scan-secrets.sh
```

**2. Dependency Scanning**
```bash
./scripts/scan-dependencies.sh
```

**3. Code Security Scanning**
```bash
./scripts/scan-code.sh
```

**4. Container Scanning**
```bash
./scripts/scan-containers.sh
```

## Integration with CI/CD

### GitHub Actions
The pipeline automatically runs on:
- Every pull request
- Commits to main branch
- Scheduled daily scans

### Jenkins
```groovy
stage('Security Scanning') {
    parallel {
        stage('Secret Scan') {
            steps {
                sh './scripts/scan-secrets.sh'
            }
        }
        stage('SAST') {
            steps {
                sh './scripts/scan-code.sh'
            }
        }
    }
}
```

## Understanding Results

### Severity Levels
- **CRITICAL**: Fix immediately! Serious security risk
- **HIGH**: Fix soon, significant vulnerability
- **MEDIUM**: Fix in next release
- **LOW**: Fix when convenient

### Common Vulnerabilities Found
1. **Hardcoded Secrets**: Passwords in code
2. **SQL Injection**: Unsafe database queries
3. **XSS**: Cross-site scripting vulnerabilities
4. **Outdated Dependencies**: Libraries with known issues
5. **Insecure Configurations**: Weak security settings

## Fixing Vulnerabilities

### Update Dependencies
```bash
# Node.js
npm audit fix

# Python
pip install --upgrade vulnerable-package

# Docker base image
FROM node:18-alpine  # Use specific versions
```

### Remove Secrets
```bash
# Use environment variables instead
DATABASE_PASSWORD=${DB_PASSWORD}

# Store in secrets manager
aws secretsmanager get-secret-value --secret-id db-password
```

## Best Practices
- **Scan Early**: Check during development, not just before release
- **Fail Fast**: Block builds with critical vulnerabilities
- **Auto-fix**: Use automated dependency updates (Dependabot)
- **Track Progress**: Monitor vulnerability trends over time
- **Educate Team**: Share findings and how to fix

## Security Reports
Reports are generated in multiple formats:
- **JSON**: Machine-readable for automation
- **HTML**: Human-friendly reports
- **SARIF**: Security Analysis Results Interchange Format
- **CSV**: Easy to import into spreadsheets

## Setting Thresholds
Configure in `.security-config.yml`:
```yaml
thresholds:
  critical: 0    # Fail if any critical
  high: 5        # Allow up to 5 high severity
  medium: 20
  low: 100
```

## Cost
Most tools are free and open source! For enterprise features, consider:
- Snyk: $0-$129/month
- GitHub Advanced Security: Included with Enterprise
