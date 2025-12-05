#!/usr/bin/env python3
"""
Simple ML Model Training Script
Trains a machine learning model and saves it
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
import joblib
import os
from datetime import datetime

def load_data(filepath):
    """Load training data from CSV file"""
    print(f"Loading data from {filepath}...")
    df = pd.read_csv(filepath)
    return df

def prepare_data(df):
    """Prepare data for training"""
    print("Preparing data...")
    
    # Separate features (X) and target (y)
    # Adjust column names based on your dataset
    X = df.drop('target', axis=1)  # Features (all columns except target)
    y = df['target']  # Target variable
    
    # Split data into training and testing sets
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    return X_train, X_test, y_train, y_test

def train_model(X_train, y_train):
    """Train a machine learning model"""
    print("Training model...")
    
    # Create and train Random Forest model
    model = RandomForestClassifier(
        n_estimators=100,
        random_state=42,
        max_depth=10
    )
    
    model.fit(X_train, y_train)
    print("Model training completed!")
    
    return model

def evaluate_model(model, X_test, y_test):
    """Evaluate model performance"""
    print("Evaluating model...")
    
    # Make predictions
    y_pred = model.predict(X_test)
    
    # Calculate accuracy
    accuracy = accuracy_score(y_test, y_pred)
    print(f"Model Accuracy: {accuracy:.4f}")
    
    # Print detailed classification report
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred))
    
    return accuracy

def save_model(model, model_dir='models'):
    """Save trained model to disk"""
    # Create models directory if it doesn't exist
    os.makedirs(model_dir, exist_ok=True)
    
    # Generate filename with timestamp
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    model_filename = f"{model_dir}/model_{timestamp}.pkl"
    
    # Save model
    joblib.dump(model, model_filename)
    print(f"Model saved to {model_filename}")
    
    return model_filename

def main():
    """Main training pipeline"""
    print("=" * 50)
    print("ML Model Training Pipeline")
    print("=" * 50)
    
    # Step 1: Load data
    # Replace with your actual data file
    data_file = 'data/training_data.csv'
    
    if not os.path.exists(data_file):
        print(f"Error: Data file {data_file} not found!")
        print("Creating sample data for demonstration...")
        # Create sample data
        os.makedirs('data', exist_ok=True)
        np.random.seed(42)
        n_samples = 1000
        X_sample = np.random.randn(n_samples, 5)
        y_sample = (X_sample.sum(axis=1) > 0).astype(int)
        df_sample = pd.DataFrame(X_sample, columns=[f'feature_{i}' for i in range(5)])
        df_sample['target'] = y_sample
        df_sample.to_csv(data_file, index=False)
        print(f"Sample data created at {data_file}")
    
    df = load_data(data_file)
    
    # Step 2: Prepare data
    X_train, X_test, y_train, y_test = prepare_data(df)
    
    # Step 3: Train model
    model = train_model(X_train, y_train)
    
    # Step 4: Evaluate model
    accuracy = evaluate_model(model, X_test, y_test)
    
    # Step 5: Save model
    model_path = save_model(model)
    
    print("\n" + "=" * 50)
    print("Training Pipeline Completed Successfully!")
    print(f"Model saved at: {model_path}")
    print("=" * 50)

if __name__ == "__main__":
    main()
