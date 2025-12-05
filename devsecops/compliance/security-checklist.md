# Security Checklist

Use this checklist before deploying to production.

## Code Security

- [ ] No hardcoded secrets in code
- [ ] Input validation on all user inputs
- [ ] Output encoding to prevent XSS
- [ ] Parameterized queries (no SQL injection)
- [ ] Error messages don't leak sensitive info
- [ ] Authentication required for sensitive operations
- [ ] Authorization checks in place

## Dependencies

- [ ] All dependencies scanned for vulnerabilities
- [ ] No known high/critical vulnerabilities
- [ ] Dependencies up to date
- [ ] Only trusted sources used

## Infrastructure

- [ ] HTTPS enabled (no HTTP)
- [ ] Security headers configured (CSP, HSTS, etc.)
- [ ] Firewall rules configured
- [ ] Default passwords changed
- [ ] Unnecessary services disabled
- [ ] Regular backups configured

## Secrets

- [ ] Secrets stored in secret management tool
- [ ] No secrets in Git history
- [ ] Different secrets for each environment
- [ ] Secrets rotated regularly

## Monitoring

- [ ] Security events logged
- [ ] Alerts configured for suspicious activity
- [ ] Monitoring dashboards set up
- [ ] Incident response plan documented

## Compliance

- [ ] Privacy policy in place
- [ ] GDPR compliance (if applicable)
- [ ] Data retention policy defined
- [ ] User consent obtained where needed
