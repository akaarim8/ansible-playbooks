# 🔑 Project 01: Secrets Management

## What is Secrets Management?

**In simple terms:** Safely storing sensitive data like passwords, API keys, and certificates - never in your code!

**Common Mistakes:**
- ❌ Passwords hardcoded in code
- ❌ API keys in config files pushed to git
- ❌ Secrets in environment variables in plain text
- ❌ Sharing secrets via email or Slack

**The Right Way:**
- ✅ Store secrets in a secure vault
- ✅ Access secrets at runtime, not build time
- ✅ Rotate secrets regularly
- ✅ Audit who accessed what

---

## 🎯 What You'll Learn

1. Using environment variables safely
2. Using `.env` files (with `.gitignore`)
3. Encrypting secrets with SOPS
4. Introduction to HashiCorp Vault

---

## 📁 Project Files

```
01-secrets-management/
├── good-example/
│   ├── app.py           # App that reads secrets properly
│   ├── .env.example     # Template (safe to commit)
│   └── .gitignore       # Ignores .env file
├── sops-example/
│   ├── secrets.enc.yaml # Encrypted secrets (safe to commit)
│   └── README.md
├── vault-example/
│   └── docker-compose.yml
└── README.md
```

---

## 🚀 Part 1: Environment Variables

### The Wrong Way ❌

```python
# NEVER DO THIS!
password = "super_secret_password"
api_key = "sk-1234567890abcdef"
```

### The Right Way ✅

```python
import os

# Read from environment variable
password = os.getenv("DATABASE_PASSWORD")
api_key = os.getenv("API_KEY")

if not password:
    raise ValueError("DATABASE_PASSWORD not set!")
```

### Using .env Files

1. Create `.env.example` (template, safe to commit):
```
DATABASE_PASSWORD=your_password_here
API_KEY=your_api_key_here
```

2. Create `.env` (real secrets, NEVER commit):
```
DATABASE_PASSWORD=actual_secret_password
API_KEY=sk-actual-api-key-12345
```

3. Add to `.gitignore`:
```
.env
*.pem
*.key
```

---

## 🚀 Part 2: SOPS (Encrypted Files)

SOPS encrypts files so you CAN commit them to git!

### Install SOPS

```bash
# Download SOPS
wget https://github.com/getsops/sops/releases/download/v3.8.1/sops-v3.8.1.linux.amd64
chmod +x sops-v3.8.1.linux.amd64
sudo mv sops-v3.8.1.linux.amd64 /usr/local/bin/sops
```

### Using SOPS with Age (Simple Encryption)

```bash
# Install age (encryption tool)
sudo apt install age

# Generate a key
age-keygen -o key.txt
# Save this key somewhere safe!

# Create a secrets file
echo "password: my_secret" > secrets.yaml

# Encrypt it
sops --encrypt --age $(cat key.txt | grep public | cut -d: -f2 | tr -d ' ') secrets.yaml > secrets.enc.yaml

# Decrypt it
SOPS_AGE_KEY_FILE=key.txt sops --decrypt secrets.enc.yaml
```

---

## 🚀 Part 3: HashiCorp Vault (Production-Ready)

Vault is a full secrets management system. Great for teams.

### Quick Start with Docker

```bash
# Start Vault in development mode
docker run -d \
  --name vault \
  -p 8200:8200 \
  -e 'VAULT_DEV_ROOT_TOKEN_ID=myroot' \
  hashicorp/vault:latest

# Access Vault UI at http://localhost:8200
# Token: myroot
```

### Store and Retrieve Secrets

```bash
# Set the Vault address
export VAULT_ADDR='http://localhost:8200'
export VAULT_TOKEN='myroot'

# Store a secret
vault kv put secret/myapp password=supersecret

# Retrieve a secret
vault kv get secret/myapp
```

---

## ✅ Success Checklist

- [ ] Never commit real secrets to git
- [ ] Use `.gitignore` for sensitive files
- [ ] Environment variables for simple cases
- [ ] SOPS for encrypted files in git
- [ ] Vault for team/production use

---

## 🎓 What You Learned

1. **Never hardcode secrets** - Always use environment variables
2. **.env files** - Local development secrets
3. **.gitignore** - Prevent accidental commits
4. **SOPS** - Encrypt secrets for git
5. **Vault** - Enterprise secrets management

---

## 🔜 Next Steps

Move on to **Project 02: Container Security** to learn about scanning Docker images!
