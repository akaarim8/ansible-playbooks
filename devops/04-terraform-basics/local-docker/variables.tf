# Variables for the Docker Terraform configuration
# These make the configuration reusable and customizable

variable "container_name" {
  description = "Name for the Docker container"
  type        = string
  default     = "terraform-nginx"
}

variable "external_port" {
  description = "Port to expose on the host machine"
  type        = number
  default     = 8080
}
