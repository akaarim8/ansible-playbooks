# Terraform AWS Infrastructure as Code

## Overview
Complete AWS infrastructure setup using Terraform with VPC, EC2, RDS, S3, and Auto Scaling.

## What This Project Does
This project helps you automatically create and manage all your cloud infrastructure on Amazon Web Services (AWS) using code instead of clicking buttons. It's like having a blueprint for your entire cloud setup.

## Infrastructure Components
- **VPC**: Isolated network with public/private subnets across multiple availability zones
- **EC2**: Auto-scaling web servers with Load Balancer
- **RDS**: PostgreSQL database with Multi-AZ
- **S3**: Object storage with versioning and encryption
- **CloudWatch**: Monitoring and alerting
- **IAM**: Roles and policies for secure access
- **Route53**: DNS management

## Prerequisites
- AWS Account with access keys
- Terraform installed (v1.0+)
- AWS CLI configured

## Project Structure
```
├── main.tf              # Main configuration
├── variables.tf         # Input variables
├── outputs.tf          # Output values
├── terraform.tfvars    # Variable values (don't commit!)
├── modules/
│   ├── vpc/           # VPC module
│   ├── ec2/           # EC2 and autoscaling
│   ├── rds/           # Database module
│   ├── s3/            # S3 bucket module
│   └── monitoring/    # CloudWatch module
└── environments/
    ├── dev/
    ├── staging/
    └── prod/
```

## Quick Start

### 1. Configure AWS credentials
```bash
aws configure
# Enter your AWS Access Key ID
# Enter your AWS Secret Access Key
# Enter your default region (e.g., us-east-1)
```

### 2. Initialize Terraform
```bash
cd /workspace/devops-projects/02-terraform-aws-infrastructure
terraform init
```

### 3. Review the plan
```bash
terraform plan
```

### 4. Apply the configuration
```bash
terraform apply
```

### 5. View outputs
```bash
terraform output
```

## Key Concepts You'll Learn
- **Infrastructure as Code (IaC)**: Manage infrastructure using code files
- **State Management**: Terraform tracks what's been created
- **Modules**: Reusable infrastructure components
- **Variables**: Make your infrastructure flexible
- **Outputs**: Get information about created resources
- **Remote State**: Store state files securely in S3

## Cost Optimization
- Uses t3.micro instances (free tier eligible)
- Auto-scaling to minimize costs
- S3 lifecycle policies for old data
- CloudWatch for resource monitoring

## Security Features
- Private subnets for databases
- Security groups with minimal access
- Encrypted S3 buckets
- IAM roles with least privilege
- VPC Flow Logs for audit

## Clean Up (Important!)
To avoid AWS charges, destroy everything when done:
```bash
terraform destroy
```

## Environments
Switch between dev/staging/prod:
```bash
terraform workspace new dev
terraform workspace select dev
terraform apply -var-file="environments/dev/terraform.tfvars"
```
