ui = true

storage "file" {
  path = "/vault/data"
}

# PostgreSQL backend (uncomment for production)
# storage "postgresql" {
#   connection_url = "postgres://vault:vault@postgres:5432/vault?sslmode=disable"
# }

# Consul backend for HA (uncomment for HA setup)
# storage "consul" {
#   address = "consul:8500"
#   path    = "vault/"
# }

listener "tcp" {
  address     = "0.0.0.0:8200"
  tls_disable = 1
  # In production, enable TLS:
  # tls_cert_file = "/vault/certs/vault.crt"
  # tls_key_file  = "/vault/certs/vault.key"
}

api_addr = "http://127.0.0.1:8200"
cluster_addr = "https://127.0.0.1:8201"

# Enable audit logging
# audit "file" {
#   file_path = "/vault/logs/audit.log"
# }

# Telemetry
telemetry {
  prometheus_retention_time = "30s"
  disable_hostname = true
}

# Seal configuration (auto-unseal with cloud KMS in production)
# seal "awskms" {
#   region     = "us-east-1"
#   kms_key_id = "your-kms-key-id"
# }
