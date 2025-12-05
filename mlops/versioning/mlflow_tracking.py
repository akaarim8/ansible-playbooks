#!/usr/bin/env python3
"""
MLflow Model Versioning Example
Tracks experiments, models, and their versions
"""

import mlflow
import mlflow.sklearn
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score
import os

# Set MLflow tracking URI (where to store experiments)
# For local: file:///path/to/mlruns
# For remote: http://your-mlflow-server:5000
mlflow.set_tracking_uri("file:./mlruns")

def train_with_mlflow():
    """Train model with MLflow tracking"""
    
    # Create or load sample data
    print("Preparing data...")
    np.random.seed(42)
    n_samples = 1000
    X = np.random.randn(n_samples, 5)
    y = (X.sum(axis=1) > 0).astype(int)
    
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    # Start MLflow run
    with mlflow.start_run(run_name="random_forest_experiment"):
        
        # Log parameters (model settings)
        mlflow.log_param("n_estimators", 100)
        mlflow.log_param("max_depth", 10)
        mlflow.log_param("random_state", 42)
        
        # Train model
        print("Training model...")
        model = RandomForestClassifier(
            n_estimators=100,
            max_depth=10,
            random_state=42
        )
        model.fit(X_train, y_train)
        
        # Make predictions
        y_pred = model.predict(X_test)
        
        # Calculate metrics
        accuracy = accuracy_score(y_test, y_pred)
        precision = precision_score(y_test, y_pred)
        recall = recall_score(y_test, y_pred)
        
        # Log metrics
        mlflow.log_metric("accuracy", accuracy)
        mlflow.log_metric("precision", precision)
        mlflow.log_metric("recall", recall)
        
        print(f"Accuracy: {accuracy:.4f}")
        print(f"Precision: {precision:.4f}")
        print(f"Recall: {recall:.4f}")
        
        # Log model
        mlflow.sklearn.log_model(
            model,
            "model",
            registered_model_name="RandomForestClassifier"
        )
        
        # Log additional artifacts (files)
        # Example: Save feature importance plot
        import matplotlib.pyplot as plt
        feature_importance = pd.DataFrame({
            'feature': [f'feature_{i}' for i in range(5)],
            'importance': model.feature_importances_
        }).sort_values('importance', ascending=False)
        
        plt.figure(figsize=(10, 6))
        plt.barh(feature_importance['feature'], feature_importance['importance'])
        plt.xlabel('Importance')
        plt.title('Feature Importance')
        plt.tight_layout()
        plt.savefig('feature_importance.png')
        mlflow.log_artifact('feature_importance.png')
        
        print("\nModel logged to MLflow!")
        print(f"Run ID: {mlflow.active_run().info.run_id}")
        print(f"View results: mlflow ui")

def load_model_from_registry(model_name, version=None):
    """Load a specific model version from MLflow registry"""
    if version:
        model_uri = f"models:/{model_name}/{version}"
    else:
        # Load latest version
        model_uri = f"models:/{model_name}/latest"
    
    model = mlflow.sklearn.load_model(model_uri)
    print(f"Loaded model: {model_uri}")
    return model

if __name__ == "__main__":
    print("=" * 50)
    print("MLflow Model Versioning Example")
    print("=" * 50)
    
    # Train and track model
    train_with_mlflow()
    
    # Example: Load model from registry
    # model = load_model_from_registry("RandomForestClassifier", version=1)
    
    print("\nTo view MLflow UI, run: mlflow ui")
    print("Then open http://localhost:5000 in your browser")
