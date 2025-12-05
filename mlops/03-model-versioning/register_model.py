"""
Model Registration with MLflow Model Registry
This script shows how to register models after training.
"""

import mlflow
from mlflow import MlflowClient


def register_latest_model(experiment_name: str, model_name: str):
    """
    Find the best run from an experiment and register it.
    
    Args:
        experiment_name: Name of the MLflow experiment
        model_name: Name to register the model under
    """
    client = MlflowClient()
    
    # Get experiment
    experiment = mlflow.get_experiment_by_name(experiment_name)
    if not experiment:
        print(f"❌ Experiment '{experiment_name}' not found!")
        print("   Run train_with_tracking.py first.")
        return
    
    # Search for best run by accuracy
    runs = mlflow.search_runs(
        experiment_ids=[experiment.experiment_id],
        order_by=["metrics.accuracy DESC"],
        max_results=1
    )
    
    if runs.empty:
        print(f"❌ No runs found in experiment '{experiment_name}'!")
        return
    
    best_run = runs.iloc[0]
    run_id = best_run['run_id']
    accuracy = best_run['metrics.accuracy']
    
    print(f"📊 Best run found:")
    print(f"   Run ID: {run_id}")
    print(f"   Accuracy: {accuracy:.4f}")
    
    # Register the model
    model_uri = f"runs:/{run_id}/model"
    
    try:
        result = mlflow.register_model(
            model_uri=model_uri,
            name=model_name
        )
        print(f"\n✅ Model registered successfully!")
        print(f"   Model Name: {model_name}")
        print(f"   Version: {result.version}")
        
        # Add description
        client.update_model_version(
            name=model_name,
            version=result.version,
            description=f"Iris classifier with accuracy {accuracy:.4f}"
        )
        
        return result
        
    except Exception as e:
        print(f"❌ Error registering model: {e}")


def list_registered_models():
    """List all registered models."""
    client = MlflowClient()
    
    print("\n📦 Registered Models:")
    print("-" * 50)
    
    for model in client.search_registered_models():
        print(f"\nModel: {model.name}")
        for version in model.latest_versions:
            print(f"  Version {version.version}: {version.current_stage}")
            print(f"    Run ID: {version.run_id}")


if __name__ == "__main__":
    print("=" * 60)
    print("MLflow Model Registration Demo")
    print("=" * 60)
    
    # Register the best model from our experiment
    register_latest_model(
        experiment_name="iris-classification",
        model_name="iris-classifier"
    )
    
    # List all registered models
    list_registered_models()
