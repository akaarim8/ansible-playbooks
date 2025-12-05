# Security Policies

Security rules and best practices for development.

## Pre-commit Hooks

Automatically check code before committing to prevent security issues.

### Setup

1. Install pre-commit:
   ```bash
   pip install pre-commit
   ```

2. Install hooks:
   ```bash
   pre-commit install
   ```

3. Test hooks:
   ```bash
   pre-commit run --all-files
   ```

### What It Checks

- **Secrets**: Detects passwords, API keys in code
- **Private keys**: Finds SSH/SSL keys
- **File validation**: Checks YAML, JSON syntax
- **Security issues**: Runs security scanners

## Security Best Practices

### 1. Input Validation
Always validate and sanitize user input.

```javascript
// ❌ Bad
const query = "SELECT * FROM users WHERE id = " + userId;

// ✅ Good
const query = "SELECT * FROM users WHERE id = $1";
db.query(query, [userId]);
```

### 2. Authentication
Use strong authentication.

- Minimum password length: 12 characters
- Require special characters, numbers
- Implement rate limiting
- Use multi-factor authentication (MFA)

### 3. Authorization
Check permissions for every action.

```javascript
// ✅ Good
if (user.role !== 'admin') {
  return res.status(403).json({ error: 'Forbidden' });
}
```

### 4. Encryption
Encrypt sensitive data.

- Use HTTPS (TLS 1.2+)
- Encrypt data at rest
- Hash passwords (bcrypt, Argon2)
- Use secure random generators

### 5. Error Handling
Don't leak information in errors.

```javascript
// ❌ Bad
throw new Error("User not found: " + userId);

// ✅ Good
throw new Error("Authentication failed");
```

## Reporting Security Issues

If you find a security vulnerability:

1. **DO NOT** create a public issue
2. Email: security@yourcompany.com
3. Include:
   - Description of issue
   - Steps to reproduce
   - Potential impact
   - Suggested fix (if any)

## Resources

- OWASP: https://owasp.org/
- CWE: https://cwe.mitre.org/
- Security.txt: https://securitytxt.org/
