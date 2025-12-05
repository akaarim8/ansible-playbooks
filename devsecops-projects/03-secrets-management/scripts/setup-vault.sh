#!/bin/bash
# HashiCorp Vault Setup Script

set -e

VAULT_ADDR="http://localhost:8200"
VAULT_TOKEN="root"  # Change in production!

echo "Setting up HashiCorp Vault..."

# Wait for Vault to be ready
echo "Waiting for Vault to start..."
sleep 5

# Set environment variables
export VAULT_ADDR="$VAULT_ADDR"
export VAULT_TOKEN="$VAULT_TOKEN"

# Enable KV secrets engine v2
echo "Enabling KV secrets engine..."
vault secrets enable -version=2 kv || echo "KV already enabled"

# Create policies
echo "Creating policies..."
vault policy write app-policy - <<EOF
path "secret/data/app/*" {
  capabilities = ["read"]
}

path "secret/data/database/*" {
  capabilities = ["read"]
}

path "secret/metadata/*" {
  capabilities = ["list"]
}
EOF

vault policy write admin-policy - <<EOF
path "secret/*" {
  capabilities = ["create", "read", "update", "delete", "list"]
}

path "sys/policies/*" {
  capabilities = ["create", "read", "update", "delete", "list"]
}
EOF

# Enable AppRole authentication
echo "Enabling AppRole authentication..."
vault auth enable approle || echo "AppRole already enabled"

# Create AppRole
vault write auth/approle/role/my-app \
    token_policies="app-policy" \
    token_ttl=1h \
    token_max_ttl=4h \
    secret_id_ttl=24h

# Get RoleID and SecretID
ROLE_ID=$(vault read -field=role_id auth/approle/role/my-app/role-id)
SECRET_ID=$(vault write -f -field=secret_id auth/approle/role/my-app/secret-id)

echo "AppRole created!"
echo "RoleID: $ROLE_ID"
echo "SecretID: $SECRET_ID"
echo "Save these securely!"

# Create sample secrets
echo "Creating sample secrets..."

vault kv put secret/app/config \
    api_key="sk_test_123456789" \
    environment="production"

vault kv put secret/database/prod \
    username="dbadmin" \
    password="ChangeMe123!" \
    host="db.example.com" \
    port="5432"

vault kv put secret/api/external \
    stripe_key="sk_live_xxxx" \
    sendgrid_key="SG.xxxx" \
    aws_access_key="AKIA..." \
    aws_secret_key="xxxx"

# Enable audit logging
echo "Enabling audit logging..."
vault audit enable file file_path=/vault/logs/audit.log || echo "Audit already enabled"

# Create database role for dynamic secrets (example)
echo "Setting up dynamic database credentials..."
vault secrets enable database || echo "Database secrets already enabled"

vault write database/config/postgresql \
    plugin_name=postgresql-database-plugin \
    allowed_roles="my-app" \
    connection_url="postgresql://{{username}}:{{password}}@postgres:5432/postgres?sslmode=disable" \
    username="vault" \
    password="vault" || echo "DB config failed (this is expected in dev mode)"

# Create encryption key for transit secrets engine
echo "Setting up transit secrets engine..."
vault secrets enable transit || echo "Transit already enabled"
vault write -f transit/keys/my-app-key || echo "Key already exists"

echo ""
echo "========================================="
echo "Vault setup complete!"
echo "========================================="
echo ""
echo "Access Vault UI at: http://localhost:8200"
echo "Token: $VAULT_TOKEN"
echo ""
echo "Example: Read a secret"
echo "  vault kv get secret/database/prod"
echo ""
echo "Example: Create a new secret"
echo "  vault kv put secret/app/newsecret key=value"
echo ""
