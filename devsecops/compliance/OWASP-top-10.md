# OWASP Top 10 Security Risks

The most common security vulnerabilities in web applications.

## 1. Broken Access Control
**Problem**: Users can access data they shouldn't.

**Example**: User A can see User B's private data.

**Fix**: Check permissions before allowing access.

## 2. Cryptographic Failures
**Problem**: Sensitive data not encrypted properly.

**Example**: Storing passwords in plain text.

**Fix**: Use strong encryption (bcrypt, Argon2).

## 3. Injection
**Problem**: Malicious code injected into application.

**Example**: SQL injection, XSS attacks.

**Fix**: Use parameterized queries, sanitize input.

## 4. Insecure Design
**Problem**: Security not considered in design.

**Example**: No authentication, weak architecture.

**Fix**: Design with security in mind from start.

## 5. Security Misconfiguration
**Problem**: Default settings, missing security headers.

**Example**: Default passwords, exposed admin panels.

**Fix**: Secure defaults, regular audits.

## 6. Vulnerable Components
**Problem**: Using outdated libraries with known bugs.

**Example**: Old jQuery version with XSS vulnerability.

**Fix**: Keep dependencies updated, scan regularly.

## 7. Authentication Failures
**Problem**: Weak authentication, session management.

**Example**: No password requirements, session hijacking.

**Fix**: Strong passwords, secure sessions, MFA.

## 8. Software and Data Integrity Failures
**Problem**: Untrusted sources, insecure CI/CD.

**Example**: Malicious code in dependencies.

**Fix**: Verify sources, secure pipelines.

## 9. Security Logging Failures
**Problem**: Not logging security events.

**Example**: No logs when login fails repeatedly.

**Fix**: Log security events, monitor logs.

## 10. Server-Side Request Forgery (SSRF)
**Problem**: Application makes requests to untrusted URLs.

**Example**: User input used to make internal requests.

**Fix**: Validate URLs, whitelist allowed domains.

## Resources

- OWASP Website: https://owasp.org/
- OWASP Top 10: https://owasp.org/www-project-top-ten/
