# 📊 Project 02: Experiment Tracking with MLflow

## What is Experiment Tracking?

**In simple terms:** Keeping a record of every ML experiment you run - what parameters you used, what the results were, and which model performed best.

**Without Tracking:**
- "Which notebook had the best model?"
- "What learning rate did I use?"
- "Why did this model work better?"

**With Tracking:**
- Every experiment is logged automatically
- Compare different runs side by side
- Reproduce any previous result

---

## 🎯 What You'll Learn

1. Setting up MLflow
2. Logging parameters, metrics, and models
3. Comparing experiments
4. Using the MLflow UI

---

## 📁 Project Files

```
02-experiment-tracking/
├── train_with_tracking.py   # Training script with MLflow
├── compare_experiments.py   # Compare different runs
├── requirements.txt
└── README.md
```

---

## 🚀 Getting Started

### Step 1: Install MLflow

```bash
pip install mlflow
```

### Step 2: Run the Training Script

```bash
python train_with_tracking.py
```

### Step 3: View Results in MLflow UI

```bash
# Start the MLflow UI
mlflow ui

# Open browser at http://localhost:5000
```

---

## 📝 Basic MLflow Usage

### Tracking an Experiment

```python
import mlflow

# Set experiment name
mlflow.set_experiment("my-classification-experiment")

# Start a run
with mlflow.start_run():
    # Log parameters (inputs)
    mlflow.log_param("learning_rate", 0.01)
    mlflow.log_param("n_estimators", 100)
    
    # Train your model here...
    
    # Log metrics (outputs)
    mlflow.log_metric("accuracy", 0.95)
    mlflow.log_metric("f1_score", 0.93)
    
    # Log the model
    mlflow.sklearn.log_model(model, "model")
```

### Logging Different Types

```python
# Parameters (settings)
mlflow.log_param("param_name", value)
mlflow.log_params({"param1": val1, "param2": val2})

# Metrics (results)
mlflow.log_metric("metric_name", value)
mlflow.log_metrics({"acc": 0.95, "loss": 0.05})

# Artifacts (files)
mlflow.log_artifact("path/to/file.png")
mlflow.log_artifacts("path/to/folder")

# Models
mlflow.sklearn.log_model(model, "model")
mlflow.pytorch.log_model(model, "model")
```

---

## 🔍 MLflow UI Features

The MLflow UI lets you:

1. **View all experiments** - See all runs in one place
2. **Compare runs** - Side-by-side comparison
3. **Visualize metrics** - Charts and graphs
4. **Download artifacts** - Get saved files
5. **Register models** - Move to production

---

## 📊 Comparing Experiments

```python
import mlflow

# Get all runs from an experiment
experiment = mlflow.get_experiment_by_name("my-experiment")
runs = mlflow.search_runs(experiment.experiment_id)

# Find the best run
best_run = runs.loc[runs['metrics.accuracy'].idxmax()]
print(f"Best run: {best_run['run_id']}")
print(f"Accuracy: {best_run['metrics.accuracy']}")
```

---

## 🌐 Remote Tracking Server

For team collaboration, use a remote tracking server:

```bash
# Start a tracking server
mlflow server \
    --host 0.0.0.0 \
    --port 5000 \
    --backend-store-uri sqlite:///mlflow.db \
    --default-artifact-root ./mlruns
```

Connect to it:
```python
mlflow.set_tracking_uri("http://your-server:5000")
```

---

## ✅ Success Checklist

- [ ] MLflow is installed
- [ ] Can log parameters and metrics
- [ ] Can view runs in MLflow UI
- [ ] Can compare different runs
- [ ] Understand experiment organization

---

## 🎓 What You Learned

1. **Experiment tracking** - Record every training run
2. **MLflow logging** - Log params, metrics, models
3. **MLflow UI** - Visual experiment comparison
4. **Reproducibility** - Replay any experiment

---

## 🔜 Next Steps

Move on to **Project 03: Model Versioning** to learn about DVC and model registries!
