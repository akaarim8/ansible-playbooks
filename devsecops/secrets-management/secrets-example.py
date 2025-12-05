#!/usr/bin/env python3
"""
Secrets Management Example
Demonstrates safe ways to handle sensitive data
"""

import os
from dotenv import load_dotenv

# Load environment variables from .env file
# NEVER hardcode secrets in your code!
load_dotenv()

# Method 1: Read from environment variables (RECOMMENDED)
database_url = os.getenv('DATABASE_URL')
api_key = os.getenv('API_KEY')
secret_key = os.getenv('SECRET_KEY')

# Method 2: Use default values for development (NOT for production!)
db_host = os.getenv('DB_HOST', 'localhost')
db_port = os.getenv('DB_PORT', '5432')

# Method 3: Require secrets (fail if missing)
def get_required_secret(key):
    """Get a required secret, raise error if missing"""
    value = os.getenv(key)
    if not value:
        raise ValueError(f"Required secret {key} is not set!")
    return value

# Example usage
try:
    jwt_secret = get_required_secret('JWT_SECRET')
    print("✓ JWT secret loaded successfully")
except ValueError as e:
    print(f"✗ Error: {e}")

# NEVER DO THIS:
# api_key = "sk_live_1234567890"  # ❌ BAD - Hardcoded secret!
# password = "mypassword123"      # ❌ BAD - Hardcoded password!

# Best Practices:
# 1. Use environment variables
# 2. Use secrets management services (AWS Secrets Manager, HashiCorp Vault)
# 3. Never commit secrets to git
# 4. Rotate secrets regularly
# 5. Use different secrets for dev/staging/production
