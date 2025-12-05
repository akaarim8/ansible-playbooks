"""
ML Training with MLflow Experiment Tracking
This script demonstrates how to track experiments with MLflow.
"""

import mlflow
import mlflow.sklearn
import numpy as np
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score


def train_model(n_estimators: int, max_depth: int, random_state: int = 42):
    """
    Train a Random Forest model and log everything to MLflow.
    
    Args:
        n_estimators: Number of trees in the forest
        max_depth: Maximum depth of trees
        random_state: Random seed for reproducibility
    """
    # Load data
    print("Loading data...")
    iris = load_iris()
    X = iris.data
    y = iris.target
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=random_state
    )
    
    # Start MLflow run
    with mlflow.start_run():
        print(f"\n🚀 Starting training run...")
        print(f"   n_estimators: {n_estimators}")
        print(f"   max_depth: {max_depth}")
        
        # Log parameters
        mlflow.log_param("n_estimators", n_estimators)
        mlflow.log_param("max_depth", max_depth)
        mlflow.log_param("random_state", random_state)
        mlflow.log_param("test_size", 0.2)
        mlflow.log_param("dataset", "iris")
        
        # Train model
        print("   Training model...")
        model = RandomForestClassifier(
            n_estimators=n_estimators,
            max_depth=max_depth,
            random_state=random_state
        )
        model.fit(X_train, y_train)
        
        # Make predictions
        y_pred = model.predict(X_test)
        
        # Calculate metrics
        accuracy = accuracy_score(y_test, y_pred)
        precision = precision_score(y_test, y_pred, average='weighted')
        recall = recall_score(y_test, y_pred, average='weighted')
        f1 = f1_score(y_test, y_pred, average='weighted')
        
        # Log metrics
        mlflow.log_metric("accuracy", accuracy)
        mlflow.log_metric("precision", precision)
        mlflow.log_metric("recall", recall)
        mlflow.log_metric("f1_score", f1)
        
        print(f"\n📊 Results:")
        print(f"   Accuracy:  {accuracy:.4f}")
        print(f"   Precision: {precision:.4f}")
        print(f"   Recall:    {recall:.4f}")
        print(f"   F1 Score:  {f1:.4f}")
        
        # Log model
        mlflow.sklearn.log_model(model, "model")
        
        # Log feature importance as artifact
        importance = model.feature_importances_
        np.savetxt("feature_importance.csv", importance, delimiter=",")
        mlflow.log_artifact("feature_importance.csv")
        
        print(f"\n✅ Run logged successfully!")
        print(f"   Run ID: {mlflow.active_run().info.run_id}")


def main():
    """Run multiple experiments with different parameters."""
    
    # Set experiment name
    mlflow.set_experiment("iris-classification")
    
    print("=" * 60)
    print("MLflow Experiment Tracking Demo")
    print("=" * 60)
    
    # Run experiments with different hyperparameters
    experiments = [
        {"n_estimators": 10, "max_depth": 3},
        {"n_estimators": 50, "max_depth": 5},
        {"n_estimators": 100, "max_depth": 10},
        {"n_estimators": 200, "max_depth": None},  # None = unlimited
    ]
    
    for params in experiments:
        train_model(**params)
    
    print("\n" + "=" * 60)
    print("All experiments complete!")
    print("Run 'mlflow ui' and open http://localhost:5000 to view results")
    print("=" * 60)


if __name__ == "__main__":
    main()
