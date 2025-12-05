# Terraform configuration for managing Docker containers
# This example doesn't require any cloud account!

# Tell Terraform which providers (plugins) we need
terraform {
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "~> 3.0"
    }
  }
}

# Configure the Docker provider
# This connects Terraform to your local Docker
provider "docker" {
  host = "unix:///var/run/docker.sock"
}

# ===========================================
# Pull the nginx image
# ===========================================
resource "docker_image" "nginx" {
  name         = "nginx:alpine"
  keep_locally = false  # Remove image when destroyed
}

# ===========================================
# Create an nginx container
# ===========================================
resource "docker_container" "nginx" {
  name  = var.container_name
  image = docker_image.nginx.image_id

  # Map port 8080 on host to 80 in container
  ports {
    internal = 80
    external = var.external_port
  }

  # Add some environment variables
  env = [
    "NGINX_HOST=localhost",
    "NGINX_PORT=80"
  ]

  # Restart policy
  restart = "unless-stopped"
}

# ===========================================
# Output useful information
# ===========================================
output "container_id" {
  description = "ID of the created container"
  value       = docker_container.nginx.id
}

output "container_name" {
  description = "Name of the created container"
  value       = docker_container.nginx.name
}

output "access_url" {
  description = "URL to access the nginx server"
  value       = "http://localhost:${var.external_port}"
}
