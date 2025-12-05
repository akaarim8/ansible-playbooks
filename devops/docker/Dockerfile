# Dockerfile - Instructions to build a Docker container image
# Think of it as a recipe for creating a container

# Step 1: Choose a base image (starting point)
# Python 3.9 slim = smaller, faster image
FROM python:3.9-slim

# Step 2: Set working directory inside container
# All commands run from this directory
WORKDIR /app

# Step 3: Copy requirements file first (for better caching)
# Docker caches layers, so if requirements.txt doesn't change,
# it won't reinstall dependencies
COPY requirements.txt .

# Step 4: Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Step 5: Copy rest of application code
COPY . .

# Step 6: Expose port (tell Docker which port app uses)
EXPOSE 8000

# Step 7: Set default command to run when container starts
CMD ["python", "app.py"]

# How to use:
# 1. Build: docker build -t myapp:latest .
# 2. Run: docker run -p 8000:8000 myapp:latest
# 3. Stop: Press Ctrl+C or docker stop <container-id>
