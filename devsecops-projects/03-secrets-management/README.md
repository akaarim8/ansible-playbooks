# Secrets Management

## Overview
Comprehensive secrets management solution using HashiCorp Vault, AWS Secrets Manager, and best practices for handling sensitive data.

## What This Project Does
Think of this as a super-secure vault for your passwords, API keys, and other sensitive information. Instead of writing passwords directly in your code (very dangerous!), you store them securely and your applications retrieve them when needed.

## Why Secrets Management Matters
- **Never commit secrets to Git**: Exposed keys can cost thousands in security breaches
- **Rotate secrets regularly**: Change passwords/keys automatically
- **Audit access**: Know who accessed what and when
- **Least privilege**: Apps only get the secrets they need

## Components
- **HashiCorp Vault**: Enterprise-grade secrets management
- **AWS Secrets Manager**: Cloud-native secrets storage
- **SOPS**: Encrypted config files
- **git-secrets**: Prevent committing secrets
- **External Secrets Operator**: Sync secrets to Kubernetes

## Project Structure
```
├── vault/
│   ├── docker-compose.yml
│   ├── config.hcl
│   └── policies/
├── aws-secrets-manager/
│   └── terraform/
├── kubernetes/
│   └── external-secrets/
├── scripts/
│   ├── setup-vault.sh
│   ├── rotate-secrets.sh
│   └── backup-secrets.sh
└── examples/
    ├── python/
    ├── nodejs/
    └── golang/
```

## Quick Start with HashiCorp Vault

### 1. Start Vault
```bash
cd /workspace/devsecops-projects/03-secrets-management/vault
docker-compose up -d
```

### 2. Initialize Vault
```bash
# Initialize (run once)
docker exec -it vault vault operator init

# Save the unseal keys and root token securely!
# You'll need 3 of 5 unseal keys to unlock Vault
```

### 3. Unseal Vault
```bash
docker exec -it vault vault operator unseal <KEY1>
docker exec -it vault vault operator unseal <KEY2>
docker exec -it vault vault operator unseal <KEY3>
```

### 4. Login
```bash
docker exec -it vault vault login <ROOT_TOKEN>
```

### 5. Store Your First Secret
```bash
# Store a database password
vault kv put secret/database/prod \
  username=dbadmin \
  password=SuperSecure123!

# Read it back
vault kv get secret/database/prod
```

## Using Secrets in Applications

### Python Example
```python
import hvac

# Connect to Vault
client = hvac.Client(url='http://localhost:8200', token='your-token')

# Read secret
secret = client.secrets.kv.v2.read_secret_version(path='database/prod')
username = secret['data']['data']['username']
password = secret['data']['data']['password']

# Use in your app
db_connection = f"postgresql://{username}:{password}@localhost/mydb"
```

### Node.js Example
```javascript
const vault = require('node-vault')();

async function getSecret() {
  const result = await vault.read('secret/data/database/prod');
  const { username, password } = result.data.data;
  return { username, password };
}
```

### Environment Variables (Simple Approach)
```bash
# Fetch secrets and set as env vars
export DB_PASSWORD=$(vault kv get -field=password secret/database/prod)
```

## Kubernetes Integration

### Using External Secrets Operator
```yaml
apiVersion: external-secrets.io/v1beta1
kind: SecretStore
metadata:
  name: vault-backend
spec:
  provider:
    vault:
      server: "http://vault:8200"
      path: "secret"
      version: "v2"
      auth:
        tokenSecretRef:
          name: vault-token
          key: token
---
apiVersion: external-secrets.io/v1beta1
kind: ExternalSecret
metadata:
  name: database-secret
spec:
  refreshInterval: 1h
  secretStoreRef:
    name: vault-backend
    kind: SecretStore
  target:
    name: database-credentials
  data:
  - secretKey: username
    remoteRef:
      key: database/prod
      property: username
  - secretKey: password
    remoteRef:
      key: database/prod
      property: password
```

## AWS Secrets Manager

### Store Secret
```bash
aws secretsmanager create-secret \
  --name prod/database/password \
  --secret-string "SuperSecure123!"
```

### Retrieve Secret
```python
import boto3

client = boto3.client('secretsmanager')
response = client.get_secret_value(SecretId='prod/database/password')
password = response['SecretString']
```

### Auto-Rotation
```python
# Lambda function for automatic rotation
def rotate_secret(event, context):
    # Generate new password
    new_password = generate_secure_password()
    
    # Update database
    update_database_password(new_password)
    
    # Update secret in Secrets Manager
    client.put_secret_value(
        SecretId=event['SecretId'],
        SecretString=new_password
    )
```

## Encrypted Configuration Files (SOPS)

### Encrypt a config file
```bash
# Install SOPS
brew install sops

# Encrypt file
sops --encrypt config.yaml > config.enc.yaml

# Decrypt
sops --decrypt config.enc.yaml > config.yaml

# Edit encrypted file directly
sops config.enc.yaml
```

### Example encrypted config
```yaml
# config.yaml
database:
  host: localhost
  username: admin
  password: ENC[AES256_GCM,data:encrypted_value,tag:xyz]
api_keys:
  stripe: ENC[AES256_GCM,data:encrypted_value,tag:abc]
```

## Preventing Secret Leaks

### Setup git-secrets
```bash
# Install
brew install git-secrets

# Setup in your repo
cd your-repo
git secrets --install
git secrets --register-aws

# Scan for secrets
git secrets --scan
```

### Pre-commit Hook
```yaml
# .pre-commit-config.yaml
repos:
  - repo: https://github.com/gitleaks/gitleaks
    rev: v8.18.0
    hooks:
      - id: gitleaks
```

## Secret Rotation

### Automated Rotation Script
```bash
#!/bin/bash
# rotate-secrets.sh

# Generate new password
NEW_PASSWORD=$(openssl rand -base64 32)

# Update in Vault
vault kv put secret/database/prod password="$NEW_PASSWORD"

# Update actual database
psql -U admin -c "ALTER USER dbuser PASSWORD '$NEW_PASSWORD';"

# Restart applications
kubectl rollout restart deployment/backend
```

## Best Practices

### DO's ✓
- Use secrets managers (Vault, AWS Secrets Manager)
- Rotate secrets regularly (every 90 days)
- Use different secrets for dev/staging/prod
- Audit secret access
- Encrypt secrets at rest and in transit
- Use short-lived credentials when possible

### DON'Ts ✗
- Never commit secrets to Git
- Don't hardcode secrets in source code
- Don't share secrets via email/Slack
- Don't use the same secret everywhere
- Don't store secrets in plain text files
- Don't skip access logging

## Emergency Procedures

### Secret Leaked to Git
```bash
# 1. Immediately rotate the secret
vault kv put secret/api/key value="NEW_KEY"

# 2. Remove from Git history
git filter-branch --force --index-filter \
  'git rm --cached --ignore-unmatch path/to/secret' \
  --prune-empty --tag-name-filter cat -- --all

# 3. Force push (WARNING: Team coordination needed)
git push origin --force --all

# 4. Audit: Check if the secret was used
# 5. Notify security team
```

## Compliance & Auditing
- Enable audit logging in Vault
- Monitor secret access patterns
- Regular security reviews
- Principle of least privilege
- MFA for sensitive operations

## Cost Considerations
- **HashiCorp Vault**: Free (open source) or $15/month per node (Enterprise)
- **AWS Secrets Manager**: $0.40 per secret per month + $0.05 per 10,000 API calls
- **Azure Key Vault**: $0.03 per 10,000 operations

## Troubleshooting

### Vault is sealed
```bash
vault operator unseal <KEY>
```

### Can't access secret
```bash
# Check policy
vault policy read my-policy

# Check token capabilities
vault token capabilities secret/database/prod
```
