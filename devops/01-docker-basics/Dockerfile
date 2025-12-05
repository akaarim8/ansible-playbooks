# Dockerfile - Instructions for building a Docker container
# Think of this like a recipe for your container

# Step 1: Start with a base image
# python:3.9-slim is a lightweight Python image
FROM python:3.9-slim

# Step 2: Set the working directory inside the container
# All following commands will run from /app
WORKDIR /app

# Step 3: Copy requirements first (for better caching)
# Docker caches layers - if requirements.txt hasn't changed,
# it won't reinstall packages every time you build
COPY requirements.txt .

# Step 4: Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Step 5: Copy the rest of our app code
COPY . .

# Step 6: Tell Docker which port our app uses
# This is documentation - it doesn't actually open the port
EXPOSE 5000

# Step 7: Command to run when container starts
# This runs our Python app
CMD ["python", "app.py"]
