"""
ML Model API
Serves predictions from your trained model via REST API.
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import joblib
import numpy as np
import os

# Load model
MODEL_PATH = os.getenv('MODEL_PATH', 'model.pkl')

try:
    model = joblib.load(MODEL_PATH)
    print(f"Model loaded from {MODEL_PATH}")
except FileNotFoundError:
    print(f"Warning: Model not found at {MODEL_PATH}")
    model = None

# Create FastAPI app
app = FastAPI(
    title="ML Model API",
    description="API for serving ML model predictions",
    version="1.0.0"
)

# Request model (adjust based on your features)
class PredictionRequest(BaseModel):
    feature1: float
    feature2: float
    feature3: float
    # Add more features as needed

# Response model
class PredictionResponse(BaseModel):
    prediction: int
    probability: float
    model_version: str = "1.0.0"

@app.get("/")
def root():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "model_loaded": model is not None
    }

@app.get("/health")
def health():
    """Detailed health check."""
    return {
        "status": "healthy",
        "model_loaded": model is not None,
        "model_path": MODEL_PATH
    }

@app.post("/predict", response_model=PredictionResponse)
def predict(request: PredictionRequest):
    """
    Make a prediction using the model.
    
    Example request:
    {
        "feature1": 1.5,
        "feature2": 2.3,
        "feature3": 0.8
    }
    """
    if model is None:
        raise HTTPException(
            status_code=503,
            detail="Model not loaded. Please check model path."
        )
    
    try:
        # Convert request to numpy array
        # Adjust this based on your model's expected input format
        features = np.array([[
            request.feature1,
            request.feature2,
            request.feature3
        ]])
        
        # Make prediction
        prediction = model.predict(features)[0]
        
        # Get prediction probability (if available)
        if hasattr(model, 'predict_proba'):
            probability = float(model.predict_proba(features)[0][prediction])
        else:
            probability = 1.0
        
        return PredictionResponse(
            prediction=int(prediction),
            probability=probability
        )
    
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Prediction error: {str(e)}"
        )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
