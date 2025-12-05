# ML Model Deployment

## Overview
Production-ready machine learning model deployment using FastAPI, Docker, Kubernetes, and various serving frameworks (TensorFlow Serving, TorchServe, ONNX Runtime).

## What This Project Does
After you've trained a great AI model, you need to make it available for others to use. This project shows you how to take your model and turn it into a web service that can handle millions of requests, just like how Netflix recommends movies or how Google translates text.

## Deployment Options
- **FastAPI**: Lightweight REST API for any model
- **TensorFlow Serving**: High-performance serving for TF models
- **TorchServe**: PyTorch model serving
- **ONNX Runtime**: Universal model serving
- **Triton Inference Server**: Multi-framework serving

## Key Features
- **REST API**: HTTP endpoints for predictions
- **Batch Predictions**: Process multiple inputs at once
- **Model Versioning**: Deploy multiple versions simultaneously
- **Auto-scaling**: Handle variable load
- **Monitoring**: Track latency, throughput, errors
- **A/B Testing**: Compare model versions
- **Canary Deployment**: Gradual rollout

## Project Structure
```
├── fastapi_deployment/
│   ├── app.py
│   ├── Dockerfile
│   └── requirements.txt
├── kubernetes/
│   ├── deployment.yaml
│   ├── service.yaml
│   ├── hpa.yaml          # Auto-scaling
│   └── ingress.yaml
├── models/
│   └── trained_model.pkl
├── tests/
│   ├── test_api.py
│   └── load_test.py
└── monitoring/
    └── prometheus_config.yml
```

## Quick Start - FastAPI Deployment

### 1. Create the Model Service
```python
# app.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import mlflow.pyfunc
import numpy as np
from typing import List
import logging

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="ML Model API",
    description="Production ML model serving",
    version="1.0.0"
)

# Load model at startup
model = None

@app.on_event("startup")
async def load_model():
    global model
    try:
        model = mlflow.pyfunc.load_model("models:/iris-classifier/Production")
        logger.info("Model loaded successfully")
    except Exception as e:
        logger.error(f"Failed to load model: {e}")
        raise

class PredictionRequest(BaseModel):
    features: List[List[float]]
    
    class Config:
        schema_extra = {
            "example": {
                "features": [[5.1, 3.5, 1.4, 0.2]]
            }
        }

class PredictionResponse(BaseModel):
    predictions: List[int]
    model_version: str
    confidence: List[float] = None

@app.get("/")
async def root():
    return {
        "message": "ML Model API",
        "health": "ok",
        "model_loaded": model is not None
    }

@app.get("/health")
async def health_check():
    if model is None:
        raise HTTPException(status_code=503, detail="Model not loaded")
    return {"status": "healthy"}

@app.post("/predict", response_model=PredictionResponse)
async def predict(request: PredictionRequest):
    if model is None:
        raise HTTPException(status_code=503, detail="Model not loaded")
    
    try:
        # Convert input to numpy array
        features = np.array(request.features)
        
        # Make prediction
        predictions = model.predict(features)
        
        # Get probabilities if available
        try:
            probabilities = model.predict_proba(features)
            confidence = probabilities.max(axis=1).tolist()
        except:
            confidence = None
        
        logger.info(f"Prediction made for {len(features)} samples")
        
        return PredictionResponse(
            predictions=predictions.tolist(),
            model_version="1.0.0",
            confidence=confidence
        )
    except Exception as e:
        logger.error(f"Prediction error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/batch_predict")
async def batch_predict(request: PredictionRequest):
    """Optimized batch prediction endpoint"""
    if model is None:
        raise HTTPException(status_code=503, detail="Model not loaded")
    
    try:
        features = np.array(request.features)
        predictions = model.predict(features)
        
        return {
            "predictions": predictions.tolist(),
            "count": len(predictions)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
```

### 2. Create Dockerfile
```dockerfile
FROM python:3.10-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY app.py .
COPY models/ ./models/

# Expose port
EXPOSE 8000

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
  CMD curl --fail http://localhost:8000/health || exit 1

# Run application
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
```

### 3. Run Locally
```bash
# Build image
docker build -t ml-model-api:latest .

# Run container
docker run -p 8000:8000 ml-model-api:latest
```

### 4. Test the API
```bash
curl -X POST "http://localhost:8000/predict" \
  -H "Content-Type: application/json" \
  -d '{"features": [[5.1, 3.5, 1.4, 0.2]]}'
```

## Kubernetes Deployment

### Deployment Configuration
```yaml
# deployment.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: ml-model-api
  labels:
    app: ml-model
spec:
  replicas: 3
  selector:
    matchLabels:
      app: ml-model
  template:
    metadata:
      labels:
        app: ml-model
        version: v1
    spec:
      containers:
      - name: ml-model-api
        image: ml-model-api:latest
        ports:
        - containerPort: 8000
        resources:
          requests:
            cpu: 500m
            memory: 512Mi
          limits:
            cpu: 2000m
            memory: 2Gi
        livenessProbe:
          httpGet:
            path: /health
            port: 8000
          initialDelaySeconds: 30
          periodSeconds: 10
        readinessProbe:
          httpGet:
            path: /health
            port: 8000
          initialDelaySeconds: 5
          periodSeconds: 5
        env:
        - name: MODEL_PATH
          value: "models:/iris-classifier/Production"
        - name: LOG_LEVEL
          value: "INFO"
```

### Service Configuration
```yaml
# service.yaml
apiVersion: v1
kind: Service
metadata:
  name: ml-model-service
spec:
  selector:
    app: ml-model
  ports:
  - protocol: TCP
    port: 80
    targetPort: 8000
  type: LoadBalancer
```

### Horizontal Pod Autoscaler
```yaml
# hpa.yaml
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: ml-model-hpa
spec:
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: ml-model-api
  minReplicas: 2
  maxReplicas: 20
  metrics:
  - type: Resource
    resource:
      name: cpu
      target:
        type: Utilization
        averageUtilization: 70
  - type: Resource
    resource:
      name: memory
      target:
        type: Utilization
        averageUtilization: 80
  behavior:
    scaleDown:
      stabilizationWindowSeconds: 300
      policies:
      - type: Percent
        value: 50
        periodSeconds: 60
```

### Deploy to Kubernetes
```bash
kubectl apply -f kubernetes/deployment.yaml
kubectl apply -f kubernetes/service.yaml
kubectl apply -f kubernetes/hpa.yaml

# Check status
kubectl get pods
kubectl get svc
kubectl get hpa
```

## A/B Testing & Canary Deployment

### Canary Deployment (10% traffic to new version)
```yaml
apiVersion: v1
kind: Service
metadata:
  name: ml-model-service
spec:
  selector:
    app: ml-model
  ports:
  - port: 80
    targetPort: 8000
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: ml-model-v1
spec:
  replicas: 9  # 90% traffic
  selector:
    matchLabels:
      app: ml-model
      version: v1
  template:
    metadata:
      labels:
        app: ml-model
        version: v1
    spec:
      containers:
      - name: ml-model-api
        image: ml-model-api:v1
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: ml-model-v2
spec:
  replicas: 1  # 10% traffic
  selector:
    matchLabels:
      app: ml-model
      version: v2
  template:
    metadata:
      labels:
        app: ml-model
        version: v2
    spec:
      containers:
      - name: ml-model-api
        image: ml-model-api:v2
```

## Load Testing

### Using Locust
```python
# load_test.py
from locust import HttpUser, task, between
import random

class MLModelUser(HttpUser):
    wait_time = between(1, 3)
    
    @task
    def predict(self):
        # Random iris features
        features = [
            [
                random.uniform(4.0, 8.0),
                random.uniform(2.0, 4.5),
                random.uniform(1.0, 7.0),
                random.uniform(0.1, 2.5)
            ]
        ]
        
        self.client.post(
            "/predict",
            json={"features": features}
        )
    
    @task(2)
    def health_check(self):
        self.client.get("/health")
```

```bash
# Run load test
locust -f load_test.py --host http://localhost:8000
```

## Monitoring & Observability

### Add Prometheus Metrics
```python
from prometheus_client import Counter, Histogram, generate_latest
from fastapi import Response

# Metrics
prediction_counter = Counter(
    'model_predictions_total',
    'Total predictions made',
    ['model_version', 'status']
)

prediction_latency = Histogram(
    'model_prediction_latency_seconds',
    'Prediction latency in seconds'
)

@app.get("/metrics")
async def metrics():
    return Response(
        content=generate_latest(),
        media_type="text/plain"
    )

@app.post("/predict")
async def predict(request: PredictionRequest):
    with prediction_latency.time():
        try:
            # ... prediction code ...
            prediction_counter.labels(
                model_version="1.0.0",
                status="success"
            ).inc()
        except Exception as e:
            prediction_counter.labels(
                model_version="1.0.0",
                status="error"
            ).inc()
            raise
```

## Best Practices

### Performance
- Use batch predictions when possible
- Cache frequently requested predictions
- Use async/await for I/O operations
- Profile and optimize inference code
- Use GPU for deep learning models

### Security
- API authentication (JWT tokens)
- Rate limiting
- Input validation
- HTTPS/TLS encryption
- Model encryption

### Reliability
- Health checks
- Graceful shutdown
- Circuit breakers
- Retry logic with exponential backoff
- Request timeouts

### Scalability
- Horizontal pod autoscaling
- Load balancing
- Connection pooling
- Async processing for long-running predictions

## Cost Optimization
- Use spot instances for non-critical loads
- Auto-scale down during low traffic
- Optimize model size (quantization, pruning)
- Batch predictions to reduce overhead
- Use serverless for sporadic traffic (AWS Lambda, Cloud Functions)
