# 🐳 Project 01: Docker Basics

## What is Docker?

**In simple terms:** Docker is like a "shipping container" for software. Just like shipping containers can hold anything and work on any ship, Docker containers hold your app and run on any computer.

**Problem it solves:** "It works on my computer!" - Docker ensures your app runs the same everywhere.

---

## 🎯 What You'll Build

A simple Python web app running in a Docker container.

---

## 📋 Prerequisites

```bash
# Install Docker (if not installed)
# On Ubuntu/Debian:
sudo apt update
sudo apt install docker.io -y
sudo systemctl start docker
sudo systemctl enable docker

# Add yourself to docker group (so you don't need sudo)
sudo usermod -aG docker $USER
# Then log out and back in
```

---

## 📁 Project Files

```
01-docker-basics/
├── app.py              # Simple Python web app
├── requirements.txt    # Python packages needed
├── Dockerfile          # Instructions to build container
└── README.md           # This file
```

---

## 🚀 Step-by-Step Guide

### Step 1: Understand the App

Look at `app.py` - it's a simple web server that says "Hello from Docker!"

### Step 2: Understand the Dockerfile

```dockerfile
# Think of this as a recipe for your container
FROM python:3.9-slim     # Start with a Python base image
WORKDIR /app             # Set working directory
COPY . .                 # Copy our files into the container
RUN pip install -r requirements.txt  # Install dependencies
CMD ["python", "app.py"] # Command to run when container starts
```

### Step 3: Build the Container

```bash
# Build the Docker image
# -t gives it a name (tag)
docker build -t my-first-app .

# The "." means "look in current directory for Dockerfile"
```

### Step 4: Run the Container

```bash
# Run the container
# -p 5000:5000 means "connect port 5000 on your computer to port 5000 in container"
docker run -p 5000:5000 my-first-app
```

### Step 5: Test It!

Open your browser and go to: `http://localhost:5000`

You should see: **"Hello from Docker!"**

---

## 🔧 Useful Docker Commands

```bash
# List running containers
docker ps

# List all containers (including stopped)
docker ps -a

# Stop a container
docker stop <container_id>

# Remove a container
docker rm <container_id>

# List images
docker images

# Remove an image
docker rmi <image_name>
```

---

## ✅ Success Checklist

- [ ] Docker is installed
- [ ] You built the image successfully
- [ ] The container is running
- [ ] You can see "Hello from Docker!" in browser

---

## 🎓 What You Learned

1. **Dockerfile** - Recipe for building containers
2. **docker build** - Create an image from Dockerfile
3. **docker run** - Start a container from an image
4. **Port mapping** - Connect container ports to your computer

---

## 🔜 Next Steps

Move on to **Project 02: Docker Compose** to learn how to run multiple containers together!
