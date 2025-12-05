# ⚠️ VULNERABLE DOCKERFILE - For learning purposes only!
# This shows common security mistakes - DON'T use in production

# ❌ Using a large, outdated base image
FROM ubuntu:18.04

# ❌ Running as root (default)

# ❌ Not pinning package versions
RUN apt-get update && apt-get install -y \
    python3 \
    python3-pip \
    curl \
    wget \
    vim \
    net-tools \
    && rm -rf /var/lib/apt/lists/*

# ❌ Installing packages without version pinning
RUN pip3 install flask requests

# ❌ Copying everything (might include secrets)
COPY . /app
WORKDIR /app

# ❌ Exposing unnecessary ports
EXPOSE 22 80 443 5000

# ❌ No health check

CMD ["python3", "app.py"]
