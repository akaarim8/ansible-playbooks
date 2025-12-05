# ✅ SECURE DOCKERFILE - Following security best practices

# ✅ Use minimal, updated base image with specific version
FROM python:3.11.6-slim-bookworm

# ✅ Set labels for image metadata
LABEL maintainer="your-email@example.com"
LABEL version="1.0"
LABEL description="Secure container example"

# ✅ Create non-root user
RUN groupadd -r appgroup && useradd -r -g appgroup appuser

# ✅ Set working directory
WORKDIR /app

# ✅ Copy only requirements first (for layer caching)
COPY requirements.txt .

# ✅ Install dependencies with specific versions
# Also clean up in same layer to reduce image size
RUN pip install --no-cache-dir -r requirements.txt \
    && rm -rf /root/.cache/pip

# ✅ Copy only necessary files
COPY --chown=appuser:appgroup app.py .

# ✅ Switch to non-root user
USER appuser

# ✅ Expose only necessary port
EXPOSE 5000

# ✅ Add health check
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:5000/health')" || exit 1

# ✅ Use exec form for signal handling
CMD ["python", "app.py"]
