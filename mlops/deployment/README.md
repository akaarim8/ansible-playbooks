# Model Deployment

Deploy your trained ML models as APIs for production use.

## What's Here

- `api.py` - FastAPI application serving predictions
- `Dockerfile` - Container definition
- `docker-compose.yml` - Easy deployment setup
- `requirements.txt` - Python dependencies

## Quick Start

### Option 1: Docker Compose (Easiest)

```bash
# Build and start the API
docker-compose up --build

# API will be available at http://localhost:8000
```

### Option 2: Docker

```bash
# Build image
docker build -t ml-api .

# Run container
docker run -p 8000:8000 -v $(pwd)/../models:/app/models ml-api
```

### Option 3: Direct Python

```bash
# Install dependencies
pip install -r requirements.txt

# Run API
python api.py
```

## Using the API

### Health Check

```bash
curl http://localhost:8000/health
```

### Make a Prediction

```bash
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{
    "feature1": 1.5,
    "feature2": 2.3,
    "feature3": 0.8
  }'
```

### API Documentation

Once running, visit:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Customization

1. **Update `api.py`**:
   - Adjust `PredictionRequest` to match your features
   - Update feature extraction in `/predict` endpoint

2. **Update `Dockerfile`**:
   - Change model path if needed
   - Adjust Python version

3. **Add Authentication**:
   - Add API keys
   - Use OAuth/JWT tokens

## Production Considerations

- Use a production ASGI server (Gunicorn with Uvicorn workers)
- Add rate limiting
- Implement logging
- Set up monitoring
- Use HTTPS
- Add authentication
