# Terraform - Infrastructure as Code
# This file describes what cloud resources you want

# Configure the cloud provider (example: AWS)
terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

# Configure AWS provider
provider "aws" {
  region = "us-east-1"
}

# Create a simple EC2 instance (virtual server)
resource "aws_instance" "web_server" {
  # Use Amazon Linux 2
  ami           = "ami-0c55b159cbfafe1f0"
  instance_type = "t2.micro"  # Free tier eligible

  # Add tags (labels) to identify the instance
  tags = {
    Name = "DevOps-Web-Server"
    Environment = "development"
  }
}

# Output the server's IP address
output "server_ip" {
  value = aws_instance.web_server.public_ip
}
