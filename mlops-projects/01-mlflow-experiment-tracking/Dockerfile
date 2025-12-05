FROM python:3.10-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    build-essential \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Install Python packages
RUN pip install --no-cache-dir \
    mlflow==2.9.2 \
    psycopg2-binary \
    boto3 \
    scikit-learn \
    pandas \
    numpy \
    matplotlib \
    seaborn \
    optuna

EXPOSE 5000

CMD ["mlflow", "server", "--host", "0.0.0.0"]
