"""
MLflow + Optuna: Automated Hyperparameter Tuning
This example shows how to use Optuna for hyperparameter optimization with MLflow tracking
"""

import mlflow
import mlflow.sklearn
import optuna
from sklearn.ensemble import RandomForestClassifier
from sklearn.datasets import load_iris
from sklearn.model_selection import cross_val_score
from sklearn.model_selection import train_test_split
import numpy as np

# Configure MLflow
mlflow.set_tracking_uri("http://localhost:5000")
mlflow.set_experiment("iris-hyperparameter-tuning")

# Load data
iris = load_iris()
X, y = iris.data, iris.target
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

def objective(trial):
    """Objective function for Optuna"""
    
    # Create nested MLflow run
    with mlflow.start_run(nested=True):
        # Suggest hyperparameters
        params = {
            'n_estimators': trial.suggest_int('n_estimators', 10, 300),
            'max_depth': trial.suggest_int('max_depth', 2, 32),
            'min_samples_split': trial.suggest_int('min_samples_split', 2, 20),
            'min_samples_leaf': trial.suggest_int('min_samples_leaf', 1, 10),
            'max_features': trial.suggest_categorical('max_features', ['sqrt', 'log2']),
            'bootstrap': trial.suggest_categorical('bootstrap', [True, False]),
            'random_state': 42
        }
        
        # Log parameters
        mlflow.log_params(params)
        
        # Train model with cross-validation
        model = RandomForestClassifier(**params)
        scores = cross_val_score(model, X_train, y_train, cv=5, scoring='accuracy')
        mean_accuracy = scores.mean()
        
        # Log metrics
        mlflow.log_metric("cv_accuracy_mean", mean_accuracy)
        mlflow.log_metric("cv_accuracy_std", scores.std())
        
        # Log individual fold scores
        for i, score in enumerate(scores):
            mlflow.log_metric(f"fold_{i+1}_accuracy", score)
        
        return mean_accuracy

def run_optimization(n_trials=100):
    """Run hyperparameter optimization"""
    
    # Create parent MLflow run
    with mlflow.start_run(run_name="optuna_optimization"):
        
        # Create Optuna study
        study = optuna.create_study(
            direction='maximize',
            study_name='iris_random_forest',
            pruner=optuna.pruners.MedianPruner()  # Prune unpromising trials
        )
        
        # Optimize
        print(f"Starting optimization with {n_trials} trials...")
        study.optimize(objective, n_trials=n_trials, show_progress_bar=True)
        
        # Log best results
        print("\n" + "=" * 60)
        print("Optimization Complete!")
        print("=" * 60)
        print(f"Best trial: {study.best_trial.number}")
        print(f"Best accuracy: {study.best_value:.4f}")
        print("\nBest parameters:")
        for key, value in study.best_params.items():
            print(f"  {key}: {value}")
        
        # Log best parameters and metrics to parent run
        mlflow.log_params(study.best_params)
        mlflow.log_metric("best_cv_accuracy", study.best_value)
        mlflow.log_metric("n_trials", len(study.trials))
        
        # Train final model with best parameters
        print("\n" + "=" * 60)
        print("Training final model with best parameters...")
        print("=" * 60)
        
        best_model = RandomForestClassifier(**study.best_params)
        best_model.fit(X_train, y_train)
        
        # Evaluate on test set
        test_accuracy = best_model.score(X_test, y_test)
        mlflow.log_metric("test_accuracy", test_accuracy)
        
        print(f"Test accuracy: {test_accuracy:.4f}")
        
        # Log model
        mlflow.sklearn.log_model(
            best_model,
            "best_model",
            registered_model_name="iris-classifier-optimized"
        )
        
        # Log optimization history plot
        try:
            import plotly
            fig = optuna.visualization.plot_optimization_history(study)
            fig.write_html("optimization_history.html")
            mlflow.log_artifact("optimization_history.html")
            
            fig = optuna.visualization.plot_param_importances(study)
            fig.write_html("param_importances.html")
            mlflow.log_artifact("param_importances.html")
        except Exception as e:
            print(f"Could not create plots: {e}")
        
        print("\n" + "=" * 60)
        print("View results at: http://localhost:5000")
        print("=" * 60)
        
        return study, best_model

if __name__ == "__main__":
    # Run optimization with 50 trials
    study, model = run_optimization(n_trials=50)
    
    # Print summary
    print("\nTop 5 trials:")
    print("-" * 60)
    trials_df = study.trials_dataframe()
    print(trials_df.nlargest(5, 'value')[['number', 'value', 'params_n_estimators', 
                                            'params_max_depth', 'state']])
