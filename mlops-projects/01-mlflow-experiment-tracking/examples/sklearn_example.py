"""
MLflow Example: Scikit-learn Classification
This example demonstrates how to track experiments with MLflow
"""

import mlflow
import mlflow.sklearn
from sklearn.ensemble import RandomForestClassifier
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import confusion_matrix
import numpy as np

# Configure MLflow
mlflow.set_tracking_uri("http://localhost:5000")
mlflow.set_experiment("iris-classification")

def plot_confusion_matrix(y_true, y_pred, classes):
    """Create and save confusion matrix plot"""
    cm = confusion_matrix(y_true, y_pred)
    plt.figure(figsize=(8, 6))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
                xticklabels=classes, yticklabels=classes)
    plt.title('Confusion Matrix')
    plt.ylabel('True Label')
    plt.xlabel('Predicted Label')
    plt.tight_layout()
    plt.savefig('confusion_matrix.png')
    return 'confusion_matrix.png'

def train_model(n_estimators=100, max_depth=5, min_samples_split=2):
    """Train and log a Random Forest model"""
    
    # Load data
    iris = load_iris()
    X, y = iris.data, iris.target
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    # Start MLflow run
    with mlflow.start_run(run_name=f"rf_n{n_estimators}_d{max_depth}"):
        
        # Log parameters
        params = {
            "n_estimators": n_estimators,
            "max_depth": max_depth,
            "min_samples_split": min_samples_split,
            "random_state": 42
        }
        mlflow.log_params(params)
        
        # Train model
        model = RandomForestClassifier(**params)
        model.fit(X_train, y_train)
        
        # Make predictions
        y_pred = model.predict(X_test)
        
        # Calculate metrics
        metrics = {
            "accuracy": accuracy_score(y_test, y_pred),
            "f1_score": f1_score(y_test, y_pred, average='weighted'),
            "precision": precision_score(y_test, y_pred, average='weighted'),
            "recall": recall_score(y_test, y_pred, average='weighted')
        }
        
        # Log metrics
        mlflow.log_metrics(metrics)
        
        # Log feature importance
        feature_importance = dict(zip(
            iris.feature_names,
            model.feature_importances_
        ))
        mlflow.log_dict(feature_importance, "feature_importance.json")
        
        # Create and log confusion matrix
        cm_file = plot_confusion_matrix(y_test, y_pred, iris.target_names)
        mlflow.log_artifact(cm_file)
        
        # Log model
        mlflow.sklearn.log_model(
            model, 
            "model",
            registered_model_name="iris-classifier"
        )
        
        # Log tags
        mlflow.set_tags({
            "model_type": "RandomForest",
            "dataset": "iris",
            "framework": "scikit-learn"
        })
        
        print("=" * 60)
        print(f"Run ID: {mlflow.active_run().info.run_id}")
        print("=" * 60)
        print(f"Parameters: {params}")
        print("-" * 60)
        print("Metrics:")
        for metric, value in metrics.items():
            print(f"  {metric}: {value:.4f}")
        print("=" * 60)
        
        return model, metrics

if __name__ == "__main__":
    # Train multiple models with different hyperparameters
    configs = [
        {"n_estimators": 50, "max_depth": 3},
        {"n_estimators": 100, "max_depth": 5},
        {"n_estimators": 200, "max_depth": 10},
    ]
    
    best_accuracy = 0
    best_config = None
    
    for config in configs:
        model, metrics = train_model(**config)
        if metrics["accuracy"] > best_accuracy:
            best_accuracy = metrics["accuracy"]
            best_config = config
    
    print("\n" + "=" * 60)
    print("Best Model:")
    print(f"  Config: {best_config}")
    print(f"  Accuracy: {best_accuracy:.4f}")
    print("=" * 60)
    print("\nView results at: http://localhost:5000")
