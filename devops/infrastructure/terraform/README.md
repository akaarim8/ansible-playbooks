# Infrastructure as Code (IaC)

Terraform lets you define cloud infrastructure using code instead of clicking buttons.

## What is Infrastructure as Code?

Instead of manually creating servers in a cloud console, you write code that describes what you want. This makes infrastructure:
- Reproducible
- Version controlled
- Easy to share
- Less error-prone

## Getting Started

### Prerequisites
- Install Terraform: https://www.terraform.io/downloads
- AWS account (or use another cloud provider)

### Steps

1. **Initialize Terraform:**
   ```bash
   terraform init
   ```
   This downloads the AWS provider plugin.

2. **Plan what will be created:**
   ```bash
   terraform plan
   ```
   Shows what resources Terraform will create.

3. **Create the infrastructure:**
   ```bash
   terraform apply
   ```
   Actually creates the resources.

4. **Destroy when done:**
   ```bash
   terraform destroy
   ```
   Removes all created resources.

## Files

- `main.tf` - Main infrastructure definition
- `variables.tf` - Input variables (optional)
- `outputs.tf` - Output values (optional)
