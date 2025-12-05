# Dockerfile for ML Model API
# Containerizes the model serving API

FROM python:3.9-slim

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements file
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY model_api.py .
COPY models/ ./models/

# Create directory for models if it doesn't exist
RUN mkdir -p models

# Expose API port
EXPOSE 5000

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD python -c "import requests; requests.get('http://localhost:5000/health')"

# Run the API
CMD ["python", "model_api.py"]

# Build: docker build -f Dockerfile.ml -t ml-api:latest .
# Run: docker run -p 5000:5000 ml-api:latest
