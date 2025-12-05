"""
Simple ML Pipeline
Demonstrates an end-to-end ML workflow with clear steps.
"""

import os
import json
import mlflow
import numpy as np
import pandas as pd
from datetime import datetime
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report


class MLPipeline:
    """End-to-end ML Pipeline."""
    
    def __init__(self, experiment_name: str = "ml-pipeline"):
        self.experiment_name = experiment_name
        self.data = None
        self.X_train = None
        self.X_test = None
        self.y_train = None
        self.y_test = None
        self.model = None
        self.metrics = {}
        
        # Set up MLflow
        mlflow.set_experiment(experiment_name)
        
    def step_1_load_data(self):
        """Step 1: Load and prepare raw data."""
        print("\n📥 Step 1: Loading data...")
        
        # Load iris dataset
        iris = load_iris()
        self.data = pd.DataFrame(
            data=iris.data,
            columns=iris.feature_names
        )
        self.data['target'] = iris.target
        
        print(f"   Loaded {len(self.data)} rows")
        print(f"   Features: {list(self.data.columns)}")
        
        return self
    
    def step_2_validate_data(self):
        """Step 2: Validate data quality."""
        print("\n✅ Step 2: Validating data...")
        
        # Check for missing values
        missing = self.data.isnull().sum().sum()
        print(f"   Missing values: {missing}")
        
        # Check for duplicates
        duplicates = self.data.duplicated().sum()
        print(f"   Duplicate rows: {duplicates}")
        
        # Basic stats
        print(f"   Data shape: {self.data.shape}")
        
        if missing > 0:
            raise ValueError("Data contains missing values!")
        
        return self
    
    def step_3_prepare_features(self):
        """Step 3: Prepare features for training."""
        print("\n🔧 Step 3: Preparing features...")
        
        X = self.data.drop('target', axis=1)
        y = self.data['target']
        
        # Split data
        self.X_train, self.X_test, self.y_train, self.y_test = train_test_split(
            X, y, test_size=0.2, random_state=42
        )
        
        print(f"   Training samples: {len(self.X_train)}")
        print(f"   Test samples: {len(self.X_test)}")
        
        return self
    
    def step_4_train_model(self, n_estimators: int = 100, max_depth: int = 5):
        """Step 4: Train the model."""
        print("\n🎯 Step 4: Training model...")
        
        self.model = RandomForestClassifier(
            n_estimators=n_estimators,
            max_depth=max_depth,
            random_state=42
        )
        
        self.model.fit(self.X_train, self.y_train)
        print(f"   Model trained with {n_estimators} estimators")
        
        return self
    
    def step_5_evaluate(self):
        """Step 5: Evaluate the model."""
        print("\n📊 Step 5: Evaluating model...")
        
        y_pred = self.model.predict(self.X_test)
        
        self.metrics = {
            'accuracy': accuracy_score(self.y_test, y_pred),
            'timestamp': datetime.now().isoformat()
        }
        
        print(f"   Accuracy: {self.metrics['accuracy']:.4f}")
        
        return self
    
    def step_6_register(self):
        """Step 6: Log and register the model."""
        print("\n💾 Step 6: Registering model...")
        
        with mlflow.start_run():
            # Log parameters
            mlflow.log_param("n_estimators", 100)
            mlflow.log_param("max_depth", 5)
            
            # Log metrics
            mlflow.log_metrics(self.metrics)
            
            # Log model
            mlflow.sklearn.log_model(self.model, "model")
            
            run_id = mlflow.active_run().info.run_id
            print(f"   Run ID: {run_id}")
            print(f"   Model logged to MLflow")
        
        return self
    
    def run(self):
        """Run the complete pipeline."""
        print("=" * 60)
        print("🚀 Starting ML Pipeline")
        print("=" * 60)
        
        self.step_1_load_data()
        self.step_2_validate_data()
        self.step_3_prepare_features()
        self.step_4_train_model()
        self.step_5_evaluate()
        self.step_6_register()
        
        print("\n" + "=" * 60)
        print("✅ Pipeline completed successfully!")
        print(f"   Final accuracy: {self.metrics['accuracy']:.4f}")
        print("=" * 60)
        
        return self.model, self.metrics


if __name__ == "__main__":
    pipeline = MLPipeline()
    model, metrics = pipeline.run()
