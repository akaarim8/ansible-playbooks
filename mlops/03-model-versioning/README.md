# 📦 Project 03: Model & Data Versioning

## What is Versioning?

**In simple terms:** Just like git tracks changes to code, we need to track changes to data and models.

**Problems without versioning:**
- "Which model is in production?"
- "What data was this model trained on?"
- "Can we rollback to last week's model?"

---

## 🎯 What You'll Learn

1. MLflow Model Registry
2. DVC for data versioning
3. Managing model lifecycle

---

## 📁 Project Files

```
03-model-versioning/
├── register_model.py       # Register models in MLflow
├── promote_model.py        # Promote models to production
├── dvc-example/
│   ├── .dvc/              # DVC config
│   ├── data.csv.dvc       # DVC tracking file
│   └── README.md
└── README.md
```

---

## 🚀 Part 1: MLflow Model Registry

### Register a Model

```python
import mlflow

# After training, register the model
result = mlflow.register_model(
    model_uri="runs:/<run-id>/model",
    name="iris-classifier"
)
print(f"Registered model version: {result.version}")
```

### Model Stages

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│   Staging   │ ──▶ │ Production  │ ──▶ │  Archived   │
└─────────────┘     └─────────────┘     └─────────────┘
     New model          Active             Old version
     for testing        in use             for reference
```

### Transition Model Stage

```python
from mlflow import MlflowClient

client = MlflowClient()

# Promote to staging
client.transition_model_version_stage(
    name="iris-classifier",
    version=1,
    stage="Staging"
)

# Promote to production
client.transition_model_version_stage(
    name="iris-classifier",
    version=1,
    stage="Production"
)
```

### Load Production Model

```python
import mlflow

# Load the production model
model = mlflow.pyfunc.load_model(
    model_uri="models:/iris-classifier/Production"
)

# Make predictions
predictions = model.predict(data)
```

---

## 🚀 Part 2: DVC (Data Version Control)

DVC is like git, but for large data files and ML models.

### Install DVC

```bash
pip install dvc
```

### Initialize DVC

```bash
# In your git repository
dvc init

# Configure remote storage (S3, GCS, or local)
dvc remote add -d myremote /path/to/storage
```

### Track Data Files

```bash
# Add a data file to DVC tracking
dvc add data/train.csv

# This creates data/train.csv.dvc (small text file)
# And adds data/train.csv to .gitignore

# Commit the .dvc file
git add data/train.csv.dvc data/.gitignore
git commit -m "Add training data"

# Push data to remote storage
dvc push
```

### Retrieve Data

```bash
# On another machine or after git clone
dvc pull
```

### Version Data

```bash
# Make changes to data
# ... modify data/train.csv ...

# Add new version
dvc add data/train.csv
git add data/train.csv.dvc
git commit -m "Update training data v2"
dvc push

# Checkout old version
git checkout HEAD~1 data/train.csv.dvc
dvc checkout
```

---

## 📊 When to Use What

| Scenario | Tool |
|----------|------|
| Version code | Git |
| Version small configs | Git |
| Version large data files | DVC |
| Version models | MLflow Registry or DVC |
| Track experiments | MLflow |

---

## 🔄 Workflow Example

```
1. Train model with MLflow tracking
2. Register model in MLflow Registry
3. Transition to Staging
4. Test in staging environment
5. Transition to Production
6. Monitor performance
7. Train new version
8. Repeat...
```

---

## ✅ Success Checklist

- [ ] Understand model registry concepts
- [ ] Can register models in MLflow
- [ ] Can transition between stages
- [ ] Understand DVC basics
- [ ] Can version data files

---

## 🎓 What You Learned

1. **Model Registry** - Track model versions
2. **Model Stages** - Staging → Production lifecycle
3. **DVC** - Version control for data
4. **Reproducibility** - Track what data trained which model

---

## 🔜 Next Steps

Move on to **Project 04: ML Pipeline** to automate training!
