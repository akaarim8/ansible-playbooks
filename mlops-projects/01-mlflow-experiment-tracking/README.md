# MLflow Experiment Tracking & Model Registry

## Overview
Complete machine learning experiment tracking system using MLflow for managing the ML lifecycle including experimentation, reproducibility, and deployment.

## What This Project Does
Imagine you're a scientist doing experiments. You need to write down what you tried, what worked, and what didn't. MLflow does this for your machine learning models - it tracks every experiment, saves your models, and helps you find the best one.

## Key Features
- **Experiment Tracking**: Log parameters, metrics, and artifacts
- **Model Registry**: Version and manage models
- **Model Serving**: Deploy models as REST APIs
- **Autologging**: Automatically track sklearn, TensorFlow, PyTorch experiments
- **Comparison UI**: Compare experiments visually
- **Reproducibility**: Recreate any experiment exactly

## Components
- **MLflow Tracking Server**: Central server for logging experiments
- **PostgreSQL**: Stores experiment metadata
- **MinIO**: S3-compatible storage for artifacts (models, plots)
- **MLflow UI**: Web interface for viewing experiments

## Project Structure
```
├── docker-compose.yml
├── examples/
│   ├── sklearn_example.py
│   ├── tensorflow_example.py
│   ├── pytorch_example.py
│   └── hyperparameter_tuning.py
├── models/
│   └── custom_model.py
├── notebooks/
│   └── experiment_analysis.ipynb
└── deployment/
    └── serve_model.py
```

## Quick Start

### 1. Start MLflow
```bash
cd /workspace/mlops-projects/01-mlflow-experiment-tracking
docker-compose up -d
```

### 2. Access MLflow UI
Open browser: http://localhost:5000

### 3. Run Your First Experiment
```bash
python examples/sklearn_example.py
```

## Example: Tracking a Simple ML Model

### Python Example (scikit-learn)
```python
import mlflow
import mlflow.sklearn
from sklearn.ensemble import RandomForestClassifier
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, f1_score

# Set MLflow tracking URI
mlflow.set_tracking_uri("http://localhost:5000")
mlflow.set_experiment("iris-classification")

# Load data
X, y = load_iris(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Start MLflow run
with mlflow.start_run(run_name="random_forest_v1"):
    # Log parameters
    n_estimators = 100
    max_depth = 5
    mlflow.log_param("n_estimators", n_estimators)
    mlflow.log_param("max_depth", max_depth)
    
    # Train model
    model = RandomForestClassifier(
        n_estimators=n_estimators,
        max_depth=max_depth
    )
    model.fit(X_train, y_train)
    
    # Make predictions
    y_pred = model.predict(X_test)
    
    # Log metrics
    accuracy = accuracy_score(y_test, y_pred)
    f1 = f1_score(y_test, y_pred, average='weighted')
    mlflow.log_metric("accuracy", accuracy)
    mlflow.log_metric("f1_score", f1)
    
    # Log model
    mlflow.sklearn.log_model(model, "random_forest_model")
    
    print(f"Accuracy: {accuracy:.3f}")
    print(f"F1 Score: {f1:.3f}")
```

### With Automatic Logging
```python
import mlflow
from sklearn.ensemble import RandomForestClassifier

# Enable autologging (logs everything automatically!)
mlflow.sklearn.autolog()

with mlflow.start_run():
    model = RandomForestClassifier()
    model.fit(X_train, y_train)
    # Metrics and model logged automatically!
```

## Hyperparameter Tuning

### Using Optuna with MLflow
```python
import mlflow
import optuna
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

def objective(trial):
    with mlflow.start_run(nested=True):
        # Suggest hyperparameters
        n_estimators = trial.suggest_int('n_estimators', 10, 200)
        max_depth = trial.suggest_int('max_depth', 2, 32)
        
        # Train model
        model = RandomForestClassifier(
            n_estimators=n_estimators,
            max_depth=max_depth
        )
        model.fit(X_train, y_train)
        
        # Evaluate
        accuracy = accuracy_score(y_test, model.predict(X_test))
        
        # Log to MLflow
        mlflow.log_params(trial.params)
        mlflow.log_metric("accuracy", accuracy)
        
        return accuracy

# Run optimization
with mlflow.start_run(run_name="hyperparameter_tuning"):
    study = optuna.create_study(direction='maximize')
    study.optimize(objective, n_trials=50)
    
    # Log best parameters
    mlflow.log_params(study.best_params)
    mlflow.log_metric("best_accuracy", study.best_value)
```

## Model Registry

### Register a Model
```python
# After training, register the model
model_uri = f"runs:/{run_id}/random_forest_model"
model_details = mlflow.register_model(
    model_uri=model_uri,
    name="iris-classifier"
)

# Transition to production
client = mlflow.tracking.MlflowClient()
client.transition_model_version_stage(
    name="iris-classifier",
    version=model_details.version,
    stage="Production"
)
```

### Load a Production Model
```python
import mlflow.pyfunc

# Load latest production model
model = mlflow.pyfunc.load_model(
    model_uri="models:/iris-classifier/Production"
)

# Make predictions
predictions = model.predict(new_data)
```

## Model Deployment

### Serve Model as REST API
```bash
mlflow models serve \
  -m "models:/iris-classifier/Production" \
  -p 5001 \
  --no-conda
```

### Make Predictions via API
```python
import requests
import json

# Prepare data
data = {
    "dataframe_records": [
        {"sepal_length": 5.1, "sepal_width": 3.5, 
         "petal_length": 1.4, "petal_width": 0.2}
    ]
}

# Call API
response = requests.post(
    "http://localhost:5001/invocations",
    headers={"Content-Type": "application/json"},
    data=json.dumps(data)
)

predictions = response.json()
print(predictions)
```

## Docker Deployment

### Build and Deploy Model Container
```bash
# Build Docker image with your model
mlflow models build-docker \
  -m "models:/iris-classifier/Production" \
  -n "iris-classifier:latest"

# Run container
docker run -p 8080:8080 iris-classifier:latest
```

## Tracking Deep Learning Models

### TensorFlow Example
```python
import mlflow
import mlflow.tensorflow
import tensorflow as tf

mlflow.tensorflow.autolog()

with mlflow.start_run():
    model = tf.keras.Sequential([
        tf.keras.layers.Dense(128, activation='relu'),
        tf.keras.layers.Dropout(0.2),
        tf.keras.layers.Dense(10, activation='softmax')
    ])
    
    model.compile(
        optimizer='adam',
        loss='sparse_categorical_crossentropy',
        metrics=['accuracy']
    )
    
    # Training automatically logged
    model.fit(X_train, y_train, epochs=10, validation_split=0.2)
```

### PyTorch Example
```python
import mlflow
import mlflow.pytorch
import torch
import torch.nn as nn

class Net(nn.Module):
    def __init__(self):
        super().__init__()
        self.fc = nn.Linear(784, 10)
    
    def forward(self, x):
        return self.fc(x)

mlflow.pytorch.autolog()

with mlflow.start_run():
    model = Net()
    optimizer = torch.optim.Adam(model.parameters())
    
    # Training loop
    for epoch in range(10):
        # Training code here
        loss = train_epoch(model, optimizer, train_loader)
        accuracy = evaluate(model, test_loader)
        
        # Manual logging if needed
        mlflow.log_metric("loss", loss, step=epoch)
        mlflow.log_metric("accuracy", accuracy, step=epoch)
```

## Best Practices

### Organization
- Use meaningful experiment names
- Tag runs with metadata (model type, dataset version)
- Use nested runs for hyperparameter tuning
- Archive old experiments

### Reproducibility
- Log data version/hash
- Log code version (git commit)
- Log environment (requirements.txt)
- Use MLflow Projects for packaging

### Model Management
- Use descriptive model names
- Add model descriptions and tags
- Version control model transitions
- Document model requirements

## MLflow Projects

### Create Reproducible Project
```yaml
# MLproject file
name: iris-classifier

conda_env: conda.yaml

entry_points:
  main:
    parameters:
      n_estimators: {type: int, default: 100}
      max_depth: {type: int, default: 5}
    command: "python train.py --n-estimators {n_estimators} --max-depth {max_depth}"
```

### Run Project
```bash
mlflow run . -P n_estimators=200 -P max_depth=10
```

## Monitoring & Analysis

### Compare Experiments
```python
from mlflow.tracking import MlflowClient

client = MlflowClient()
experiment = client.get_experiment_by_name("iris-classification")
runs = client.search_runs(experiment.experiment_id)

# Find best run
best_run = max(runs, key=lambda r: r.data.metrics.get("accuracy", 0))
print(f"Best accuracy: {best_run.data.metrics['accuracy']}")
```

### Query Runs
```python
# Get all runs with accuracy > 0.95
runs = client.search_runs(
    experiment_ids=[experiment_id],
    filter_string="metrics.accuracy > 0.95"
)
```

## Integration with Other Tools

- **Kubernetes**: Deploy models on K8s
- **SageMaker**: Deploy to AWS SageMaker
- **Azure ML**: Integrate with Azure
- **Databricks**: Built-in MLflow support
- **Airflow**: Orchestrate ML pipelines

## Troubleshooting

### Can't connect to tracking server
```bash
export MLFLOW_TRACKING_URI=http://localhost:5000
```

### Storage issues
Check MinIO is running and accessible

### Model won't load
Ensure dependencies match training environment
