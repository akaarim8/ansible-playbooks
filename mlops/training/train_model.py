#!/usr/bin/env python3
"""
Model Training Script
Trains a machine learning model and saves it for deployment.
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
import joblib
import os
import json
from datetime import datetime

# Configuration
RANDOM_STATE = 42
TEST_SIZE = 0.2
MODEL_DIR = '../models'
DATA_PATH = '../data/processed/train.csv'

def load_data(data_path):
    """Load training data."""
    print(f"Loading data from {data_path}...")
    df = pd.read_csv(data_path)
    return df

def prepare_data(df):
    """Prepare data for training."""
    print("Preparing data...")
    
    # Separate features and target
    # Adjust column names based on your dataset
    X = df.drop('target', axis=1)  # Features
    y = df['target']  # Target variable
    
    # Split into train and test sets
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=TEST_SIZE, random_state=RANDOM_STATE, stratify=y
    )
    
    return X_train, X_test, y_train, y_test

def train_model(X_train, y_train):
    """Train the model."""
    print("Training model...")
    
    # Create and train model
    # Using Random Forest as example - change based on your needs
    model = RandomForestClassifier(
        n_estimators=100,
        random_state=RANDOM_STATE,
        n_jobs=-1
    )
    
    model.fit(X_train, y_train)
    return model

def evaluate_model(model, X_test, y_test):
    """Evaluate model performance."""
    print("Evaluating model...")
    
    # Make predictions
    y_pred = model.predict(X_test)
    
    # Calculate metrics
    accuracy = accuracy_score(y_test, y_pred)
    
    print(f"Accuracy: {accuracy:.4f}")
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred))
    
    return {
        'accuracy': float(accuracy),
        'timestamp': datetime.now().isoformat()
    }

def save_model(model, metrics, model_dir):
    """Save model and metadata."""
    os.makedirs(model_dir, exist_ok=True)
    
    # Create versioned model name
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    model_name = f"model_{timestamp}"
    
    # Save model
    model_path = os.path.join(model_dir, f"{model_name}.pkl")
    joblib.dump(model, model_path)
    print(f"Model saved to {model_path}")
    
    # Save metrics
    metrics_path = os.path.join(model_dir, f"{model_name}_metrics.json")
    with open(metrics_path, 'w') as f:
        json.dump(metrics, f, indent=2)
    print(f"Metrics saved to {metrics_path}")
    
    return model_path, metrics_path

def main():
    """Main training pipeline."""
    print("=" * 50)
    print("ML Model Training Pipeline")
    print("=" * 50)
    
    # Load data
    df = load_data(DATA_PATH)
    
    # Prepare data
    X_train, X_test, y_train, y_test = prepare_data(df)
    
    # Train model
    model = train_model(X_train, y_train)
    
    # Evaluate model
    metrics = evaluate_model(model, X_test, y_test)
    
    # Save model
    model_path, metrics_path = save_model(model, metrics, MODEL_DIR)
    
    print("\n" + "=" * 50)
    print("Training complete!")
    print("=" * 50)

if __name__ == "__main__":
    main()
