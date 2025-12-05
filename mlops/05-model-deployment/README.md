# 🚀 Project 05: Model Deployment

## What is Model Deployment?

**In simple terms:** Making your trained model available for others to use via an API. Instead of sharing a file, you share a web endpoint.

**Without Deployment:**
```
"Here's the model file" → Recipient needs Python, same packages, knows how to load it
```

**With Deployment:**
```
"Send data to this URL" → Get predictions back instantly, no setup needed
```

---

## 🎯 What You'll Learn

1. Creating a REST API with FastAPI
2. Dockerizing the model service
3. Deploying to cloud platforms
4. Health checks and monitoring basics

---

## 📁 Project Files

```
05-model-deployment/
├── app/
│   ├── main.py           # FastAPI application
│   ├── model.py          # Model loading
│   └── schemas.py        # Request/response schemas
├── models/
│   └── model.pkl         # Saved model (or loaded from MLflow)
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

---

## 🚀 Step 1: Create FastAPI Application

FastAPI is a modern, fast web framework for building APIs with Python.

### Install FastAPI

```bash
pip install fastapi uvicorn
```

### Create the API

```python
# app/main.py
from fastapi import FastAPI
from pydantic import BaseModel
import pickle

app = FastAPI(title="ML Model API")

# Load model at startup
with open("models/model.pkl", "rb") as f:
    model = pickle.load(f)

class PredictionRequest(BaseModel):
    features: list[float]

class PredictionResponse(BaseModel):
    prediction: int
    probability: float

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/predict", response_model=PredictionResponse)
def predict(request: PredictionRequest):
    prediction = model.predict([request.features])[0]
    probability = max(model.predict_proba([request.features])[0])
    
    return PredictionResponse(
        prediction=int(prediction),
        probability=float(probability)
    )
```

### Run the API

```bash
uvicorn app.main:app --reload
# API available at http://localhost:8000
# Docs at http://localhost:8000/docs
```

---

## 🐳 Step 2: Dockerize

### Dockerfile

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Build and Run

```bash
# Build image
docker build -t ml-api .

# Run container
docker run -p 8000:8000 ml-api
```

---

## 📡 Step 3: Test the API

### Using curl

```bash
# Health check
curl http://localhost:8000/health

# Make prediction
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{"features": [5.1, 3.5, 1.4, 0.2]}'
```

### Using Python

```python
import requests

response = requests.post(
    "http://localhost:8000/predict",
    json={"features": [5.1, 3.5, 1.4, 0.2]}
)
print(response.json())
# {"prediction": 0, "probability": 0.97}
```

---

## 📊 API Documentation

FastAPI automatically generates documentation:

- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc

---

## 🌐 Deployment Options

### 1. Docker on Cloud VM

```bash
# On your cloud server
docker pull your-registry/ml-api:latest
docker run -d -p 80:8000 ml-api
```

### 2. Cloud Run (Google Cloud)

```bash
# Deploy to Cloud Run
gcloud run deploy ml-api \
  --image gcr.io/your-project/ml-api \
  --platform managed
```

### 3. AWS ECS/Fargate

Use AWS ECS for container orchestration.

### 4. Kubernetes

```yaml
# kubernetes/deployment.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: ml-api
spec:
  replicas: 3
  selector:
    matchLabels:
      app: ml-api
  template:
    spec:
      containers:
        - name: ml-api
          image: ml-api:latest
          ports:
            - containerPort: 8000
```

---

## ✅ Success Checklist

- [ ] FastAPI app created
- [ ] Model loads and predicts
- [ ] API responds to requests
- [ ] Dockerized successfully
- [ ] Health endpoint works

---

## 🎓 What You Learned

1. **FastAPI** - Modern Python web framework
2. **REST APIs** - HTTP endpoints for predictions
3. **Docker** - Package for deployment
4. **API documentation** - Automatic with FastAPI
5. **Cloud deployment** - Multiple options

---

## 🎉 Congratulations!

You've completed the MLOps projects! You now know how to:
- Structure ML projects
- Track experiments
- Version models
- Create training pipelines
- Deploy models as APIs

Continue to **Agentic AI** to learn about AI automation!
