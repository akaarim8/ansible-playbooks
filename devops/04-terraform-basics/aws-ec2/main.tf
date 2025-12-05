# Terraform configuration for AWS EC2 instance
# REQUIRES: AWS account and credentials configured

# Tell Terraform which providers we need
terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

# Configure the AWS provider
# Credentials come from environment variables or ~/.aws/credentials
provider "aws" {
  region = var.aws_region
}

# ===========================================
# Security Group (Firewall rules)
# ===========================================
resource "aws_security_group" "web_server" {
  name        = "web-server-sg"
  description = "Allow HTTP and SSH traffic"

  # Allow SSH (port 22) from anywhere
  ingress {
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
    description = "SSH access"
  }

  # Allow HTTP (port 80) from anywhere
  ingress {
    from_port   = 80
    to_port     = 80
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
    description = "HTTP access"
  }

  # Allow all outbound traffic
  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }

  tags = {
    Name = "web-server-sg"
  }
}

# ===========================================
# EC2 Instance (Virtual Server)
# ===========================================
resource "aws_instance" "web_server" {
  # Amazon Linux 2023 AMI (you may need to update this for your region)
  ami           = var.ami_id
  instance_type = var.instance_type

  # Attach our security group
  vpc_security_group_ids = [aws_security_group.web_server.id]

  # Script to run when instance starts
  user_data = <<-EOF
              #!/bin/bash
              yum update -y
              yum install -y httpd
              systemctl start httpd
              systemctl enable httpd
              echo "<h1>Hello from Terraform!</h1><p>Instance ID: $(curl -s http://169.254.169.254/latest/meta-data/instance-id)</p>" > /var/www/html/index.html
              EOF

  tags = {
    Name        = var.instance_name
    Environment = "dev"
    ManagedBy   = "terraform"
  }
}
