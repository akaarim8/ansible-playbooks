# Secrets Management

Keep passwords, API keys, and other secrets safe.

## What are Secrets?

- Passwords
- API keys
- Database credentials
- Private keys
- Tokens

## Rules

### ❌ NEVER:
- Commit secrets to Git
- Hardcode secrets in code
- Share secrets in chat/email
- Log secrets

### ✅ ALWAYS:
- Use environment variables
- Use secret management tools
- Rotate secrets regularly
- Use different secrets for each environment

## Tools

### 1. Environment Variables
Simple way to store secrets.

```bash
# .env file (never commit this!)
DATABASE_PASSWORD=secret123
API_KEY=abc123xyz
```

```javascript
// In your code
const password = process.env.DATABASE_PASSWORD;
```

### 2. Secret Management Services

**AWS Secrets Manager**
- Store secrets in AWS
- Automatic rotation
- Access control

**HashiCorp Vault**
- Open source
- Many features
- Self-hosted or cloud

**GitHub Secrets**
- For CI/CD pipelines
- Encrypted storage
- Easy to use

## Best Practices

1. **Use different secrets per environment**
   - Development: dev-secrets
   - Production: prod-secrets

2. **Rotate regularly**
   - Change passwords every 90 days
   - Rotate API keys when compromised

3. **Limit access**
   - Only give access to who needs it
   - Use least privilege principle

4. **Monitor usage**
   - Log secret access
   - Alert on suspicious activity
