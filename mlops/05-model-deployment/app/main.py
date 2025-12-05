"""
ML Model API with FastAPI
Serves predictions from a trained model via REST API.
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import List, Optional
import numpy as np
import pickle
import os

# Initialize FastAPI app
app = FastAPI(
    title="ML Model API",
    description="API for serving machine learning predictions",
    version="1.0.0"
)

# Add CORS middleware (allows requests from web browsers)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global model variable
model = None


# =============================================================================
# Pydantic Models (Request/Response Schemas)
# =============================================================================

class PredictionRequest(BaseModel):
    """Request body for predictions."""
    features: List[float] = Field(
        ...,
        description="List of input features for the model",
        example=[5.1, 3.5, 1.4, 0.2]
    )


class PredictionResponse(BaseModel):
    """Response body for predictions."""
    prediction: int = Field(..., description="Predicted class")
    prediction_label: str = Field(..., description="Human-readable label")
    probability: float = Field(..., description="Confidence score")
    probabilities: List[float] = Field(..., description="All class probabilities")


class HealthResponse(BaseModel):
    """Response body for health check."""
    status: str
    model_loaded: bool
    version: str


class BatchPredictionRequest(BaseModel):
    """Request for multiple predictions at once."""
    samples: List[List[float]] = Field(
        ...,
        description="List of samples to predict",
        example=[[5.1, 3.5, 1.4, 0.2], [6.2, 2.9, 4.3, 1.3]]
    )


# =============================================================================
# Startup Event - Load Model
# =============================================================================

@app.on_event("startup")
async def load_model():
    """Load the model when the API starts."""
    global model
    
    model_path = os.getenv("MODEL_PATH", "models/model.pkl")
    
    try:
        if os.path.exists(model_path):
            with open(model_path, "rb") as f:
                model = pickle.load(f)
            print(f"✅ Model loaded from {model_path}")
        else:
            # Create a simple model for demo purposes
            from sklearn.ensemble import RandomForestClassifier
            from sklearn.datasets import load_iris
            
            iris = load_iris()
            model = RandomForestClassifier(n_estimators=100, random_state=42)
            model.fit(iris.data, iris.target)
            
            # Save the model
            os.makedirs(os.path.dirname(model_path), exist_ok=True)
            with open(model_path, "wb") as f:
                pickle.dump(model, f)
            
            print(f"✅ Demo model created and saved to {model_path}")
            
    except Exception as e:
        print(f"❌ Error loading model: {e}")


# =============================================================================
# Endpoints
# =============================================================================

# Class labels for iris dataset
CLASS_LABELS = ["setosa", "versicolor", "virginica"]


@app.get("/", tags=["Info"])
async def root():
    """Welcome message and API info."""
    return {
        "message": "Welcome to the ML Model API!",
        "docs": "/docs",
        "health": "/health",
        "predict": "POST /predict"
    }


@app.get("/health", response_model=HealthResponse, tags=["Health"])
async def health_check():
    """Check if the API and model are working."""
    return HealthResponse(
        status="healthy",
        model_loaded=model is not None,
        version="1.0.0"
    )


@app.post("/predict", response_model=PredictionResponse, tags=["Predictions"])
async def predict(request: PredictionRequest):
    """
    Make a single prediction.
    
    - **features**: List of 4 float values (sepal length, sepal width, petal length, petal width)
    """
    if model is None:
        raise HTTPException(status_code=503, detail="Model not loaded")
    
    try:
        # Reshape for sklearn
        features = np.array(request.features).reshape(1, -1)
        
        # Get prediction
        prediction = model.predict(features)[0]
        probabilities = model.predict_proba(features)[0]
        
        return PredictionResponse(
            prediction=int(prediction),
            prediction_label=CLASS_LABELS[prediction],
            probability=float(max(probabilities)),
            probabilities=[float(p) for p in probabilities]
        )
        
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.post("/predict/batch", tags=["Predictions"])
async def predict_batch(request: BatchPredictionRequest):
    """
    Make predictions for multiple samples at once.
    """
    if model is None:
        raise HTTPException(status_code=503, detail="Model not loaded")
    
    try:
        features = np.array(request.samples)
        predictions = model.predict(features)
        probabilities = model.predict_proba(features)
        
        results = []
        for i, pred in enumerate(predictions):
            results.append({
                "prediction": int(pred),
                "prediction_label": CLASS_LABELS[pred],
                "probability": float(max(probabilities[i]))
            })
        
        return {"predictions": results}
        
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.get("/model/info", tags=["Model"])
async def model_info():
    """Get information about the loaded model."""
    if model is None:
        raise HTTPException(status_code=503, detail="Model not loaded")
    
    return {
        "model_type": type(model).__name__,
        "n_features": model.n_features_in_,
        "n_classes": len(model.classes_),
        "classes": [CLASS_LABELS[c] for c in model.classes_]
    }


# =============================================================================
# Main
# =============================================================================

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
