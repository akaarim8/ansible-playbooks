# Terraform - Infrastructure as Code
# Define cloud infrastructure in code, then create it automatically

# Configure provider (which cloud service to use)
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
  region = "us-east-1"  # Change to your preferred region
}

# Create a virtual server (EC2 instance)
resource "aws_instance" "web_server" {
  ami           = "ami-0c55b159cbfafe1f0"  # Amazon Linux image
  instance_type = "t2.micro"  # Free tier eligible
  
  tags = {
    Name = "DevOps-Web-Server"
    Environment = "development"
  }
}

# Create a security group (firewall rules)
resource "aws_security_group" "web_sg" {
  name = "web-security-group"
  
  # Allow HTTP traffic
  ingress {
    from_port   = 80
    to_port     = 80
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]  # Allow from anywhere
  }
  
  # Allow HTTPS traffic
  ingress {
    from_port   = 443
    to_port     = 443
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }
  
  # Allow SSH (for management)
  ingress {
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }
  
  # Allow all outbound traffic
  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }
}

# Output the server's public IP address
output "server_ip" {
  value = aws_instance.web_server.public_ip
}

# How to use:
# 1. Initialize: terraform init
# 2. Plan (preview changes): terraform plan
# 3. Apply (create infrastructure): terraform apply
# 4. Destroy (delete everything): terraform destroy
