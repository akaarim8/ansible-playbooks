# 🏗️ Project 04: Terraform Basics

## What is Terraform?

**In simple terms:** Terraform lets you create cloud infrastructure (servers, databases, networks) using code instead of clicking around in a web console.

**Problem it solves:** 
- Manual setup is slow and error-prone
- Hard to recreate the same environment
- No version control for infrastructure

**With Terraform:**
- Infrastructure is defined in code files
- Can be version controlled (git)
- Reproducible - same code = same infrastructure
- Easy to destroy and recreate

---

## 🎯 What You'll Build

Infrastructure as Code examples for:
1. Local Docker containers (no cloud account needed!)
2. AWS EC2 instance (requires AWS account)

---

## 📁 Project Files

```
04-terraform-basics/
├── local-docker/        # No cloud account needed
│   ├── main.tf
│   └── variables.tf
├── aws-ec2/             # Requires AWS account
│   ├── main.tf
│   ├── variables.tf
│   └── outputs.tf
└── README.md
```

---

## 🚀 Getting Started (Local Docker)

This example uses Terraform to manage Docker containers - no cloud account needed!

### Step 1: Install Terraform

```bash
# On Ubuntu/Debian
sudo apt update
sudo apt install -y gnupg software-properties-common

# Add HashiCorp GPG key
wget -O- https://apt.releases.hashicorp.com/gpg | sudo gpg --dearmor -o /usr/share/keyrings/hashicorp-archive-keyring.gpg

# Add repository
echo "deb [signed-by=/usr/share/keyrings/hashicorp-archive-keyring.gpg] https://apt.releases.hashicorp.com $(lsb_release -cs) main" | sudo tee /etc/apt/sources.list.d/hashicorp.list

# Install Terraform
sudo apt update && sudo apt install terraform

# Verify installation
terraform --version
```

### Step 2: Navigate to the Example

```bash
cd local-docker
```

### Step 3: Initialize Terraform

```bash
# Download required providers (like plugins)
terraform init
```

### Step 4: Preview Changes

```bash
# See what Terraform will create (without actually doing it)
terraform plan
```

### Step 5: Apply Changes

```bash
# Actually create the infrastructure
terraform apply

# Type "yes" when prompted
```

### Step 6: Verify

```bash
# Check if container is running
docker ps
```

### Step 7: Destroy (Clean Up)

```bash
# Remove everything Terraform created
terraform destroy

# Type "yes" when prompted
```

---

## 🔧 Basic Terraform Commands

```bash
# Initialize (download providers)
terraform init

# Preview changes
terraform plan

# Apply changes
terraform apply

# Destroy resources
terraform destroy

# Format code nicely
terraform fmt

# Validate syntax
terraform validate
```

---

## 📝 Terraform File Structure

```hcl
# main.tf - Main configuration

# Provider: What platform to use (AWS, Azure, Docker, etc.)
provider "docker" {
  host = "unix:///var/run/docker.sock"
}

# Resource: What to create
resource "docker_container" "nginx" {
  name  = "my-nginx"
  image = "nginx:latest"
  ports {
    internal = 80
    external = 8080
  }
}
```

```hcl
# variables.tf - Input variables

variable "container_name" {
  description = "Name of the container"
  default     = "my-nginx"
}
```

```hcl
# outputs.tf - Output values

output "container_id" {
  value = docker_container.nginx.id
}
```

---

## ✅ Success Checklist

- [ ] Terraform is installed
- [ ] `terraform init` runs successfully
- [ ] `terraform plan` shows resources to create
- [ ] `terraform apply` creates resources
- [ ] Resources are visible (docker ps, AWS console, etc.)
- [ ] `terraform destroy` cleans everything up

---

## 🎓 What You Learned

1. **Providers** - Connect to platforms (AWS, Docker, Azure)
2. **Resources** - Things to create (servers, containers, databases)
3. **Variables** - Make configurations reusable
4. **Outputs** - Display useful information after apply
5. **State** - Terraform tracks what it created

---

## 🔜 Next Steps

Move on to **Project 05: Kubernetes Intro** to learn container orchestration!
