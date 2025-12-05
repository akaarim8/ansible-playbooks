# Example: Properly handling secrets
# This shows the RIGHT way to handle sensitive data

import os
from dotenv import load_dotenv

# Load secrets from .env file (if it exists)
load_dotenv()


def get_secret(key: str, required: bool = True) -> str:
    """
    Get a secret from environment variables.
    
    Args:
        key: The environment variable name
        required: If True, raise error if not found
    
    Returns:
        The secret value
    """
    value = os.getenv(key)
    
    if required and not value:
        raise ValueError(f"Required secret '{key}' is not set!")
    
    return value


def main():
    # Get secrets from environment
    db_password = get_secret("DATABASE_PASSWORD")
    api_key = get_secret("API_KEY")
    optional_token = get_secret("OPTIONAL_TOKEN", required=False)
    
    # Use the secrets (never print them in production!)
    print("✅ Secrets loaded successfully!")
    print(f"  - DATABASE_PASSWORD: {'*' * len(db_password)} (hidden)")
    print(f"  - API_KEY: {api_key[:4]}...{api_key[-4:]} (partially hidden)")
    
    if optional_token:
        print(f"  - OPTIONAL_TOKEN: Set")
    else:
        print(f"  - OPTIONAL_TOKEN: Not set (optional)")


if __name__ == "__main__":
    main()
