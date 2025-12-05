"""
Model Promotion with MLflow Model Registry
This script shows how to promote models through stages.
"""

import mlflow
from mlflow import MlflowClient


def promote_model(model_name: str, version: int, stage: str):
    """
    Promote a model version to a new stage.
    
    Args:
        model_name: Name of the registered model
        version: Version number to promote
        stage: Target stage (Staging, Production, Archived)
    """
    client = MlflowClient()
    
    valid_stages = ["Staging", "Production", "Archived", "None"]
    if stage not in valid_stages:
        print(f"❌ Invalid stage. Must be one of: {valid_stages}")
        return
    
    try:
        # Transition model version
        client.transition_model_version_stage(
            name=model_name,
            version=version,
            stage=stage
        )
        print(f"✅ Model '{model_name}' v{version} promoted to {stage}")
        
    except Exception as e:
        print(f"❌ Error: {e}")


def get_production_model(model_name: str):
    """Load the production version of a model."""
    
    try:
        model = mlflow.pyfunc.load_model(
            model_uri=f"models:/{model_name}/Production"
        )
        print(f"✅ Loaded production model: {model_name}")
        return model
        
    except Exception as e:
        print(f"❌ No production model found: {e}")
        return None


def show_model_stages(model_name: str):
    """Show all versions and their stages."""
    client = MlflowClient()
    
    print(f"\n📊 Model: {model_name}")
    print("-" * 50)
    
    try:
        for version in client.search_model_versions(f"name='{model_name}'"):
            print(f"  Version {version.version}: {version.current_stage}")
    except Exception as e:
        print(f"❌ Model not found: {e}")


if __name__ == "__main__":
    print("=" * 60)
    print("MLflow Model Promotion Demo")
    print("=" * 60)
    
    model_name = "iris-classifier"
    
    # Show current stages
    show_model_stages(model_name)
    
    # Promote version 1 to Staging
    print("\n🚀 Promoting to Staging...")
    promote_model(model_name, version=1, stage="Staging")
    
    # Show updated stages
    show_model_stages(model_name)
    
    # Promote to Production
    print("\n🚀 Promoting to Production...")
    promote_model(model_name, version=1, stage="Production")
    
    # Show updated stages
    show_model_stages(model_name)
    
    # Load production model
    print("\n📦 Loading production model...")
    model = get_production_model(model_name)
