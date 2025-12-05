# Security Policy

## Reporting a Vulnerability

If you discover a security vulnerability, please report it by:

1. **Email:** security@example.com
2. **Do NOT** create a public GitHub issue

We will acknowledge receipt within 48 hours and provide a detailed response within 7 days.

## Security Standards

### Severity Classification

| Severity | Response Time | Examples |
|----------|--------------|----------|
| CRITICAL | 24 hours | RCE, Auth bypass, Data exposure |
| HIGH | 7 days | SQLi, XSS, SSRF |
| MEDIUM | 30 days | Information disclosure, DoS |
| LOW | 90 days | Minor issues |

### Security Requirements

1. **No hardcoded secrets** in code
2. **Dependencies** must be scanned and updated
3. **Containers** must pass security scans
4. **All code** must pass SAST before merge

## Automated Security Checks

This repository uses the following automated security tools:

- **Gitleaks** - Secret detection
- **Semgrep** - SAST scanning
- **Trivy** - Container and dependency scanning
- **Dependabot** - Automatic dependency updates

All security checks must pass before code can be merged.
