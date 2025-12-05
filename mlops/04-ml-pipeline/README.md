# 🔄 Project 04: ML Pipelines

## What is an ML Pipeline?

**In simple terms:** An automated workflow that takes raw data, processes it, trains a model, and produces a ready-to-use model - all without manual intervention.

**Manual Process:**
```
Download data → Clean data → Engineer features → Train model → Evaluate → Save model
(Each step done manually, error-prone)
```

**Pipeline Process:**
```
Trigger → Automated data processing → Automated training → Automated evaluation → Model ready!
```

---

## 🎯 What You'll Learn

1. Creating ML pipelines with Python
2. Using GitHub Actions for ML
3. Scheduled retraining
4. Pipeline best practices

---

## 📁 Project Files

```
04-ml-pipeline/
├── pipeline.py              # Main pipeline script
├── steps/
│   ├── data_preparation.py
│   ├── feature_engineering.py
│   ├── training.py
│   └── evaluation.py
├── .github/
│   └── workflows/
│       └── ml-pipeline.yml
└── README.md
```

---

## 🔄 Pipeline Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         ML Pipeline                              │
└─────────────────────────────────────────────────────────────────┘
        │
        ▼
┌───────────────┐
│ 1. Data       │  → Load raw data
│    Ingestion  │  → Validate data quality
└───────────────┘
        │
        ▼
┌───────────────┐
│ 2. Data       │  → Clean missing values
│    Processing │  → Handle outliers
└───────────────┘
        │
        ▼
┌───────────────┐
│ 3. Feature    │  → Create new features
│    Engineering│  → Scale/normalize
└───────────────┘
        │
        ▼
┌───────────────┐
│ 4. Training   │  → Train model
│               │  → Log to MLflow
└───────────────┘
        │
        ▼
┌───────────────┐
│ 5. Evaluation │  → Calculate metrics
│               │  → Compare to baseline
└───────────────┘
        │
        ▼
┌───────────────┐
│ 6. Register   │  → Save model
│               │  → Update registry
└───────────────┘
```

---

## 🚀 Simple Python Pipeline

```python
# pipeline.py
from steps import data_prep, features, training, evaluation

def run_pipeline():
    """Run the complete ML pipeline."""
    
    print("Step 1: Loading data...")
    data = data_prep.load_data()
    
    print("Step 2: Processing data...")
    clean_data = data_prep.clean_data(data)
    
    print("Step 3: Engineering features...")
    features_data = features.build_features(clean_data)
    
    print("Step 4: Training model...")
    model = training.train_model(features_data)
    
    print("Step 5: Evaluating model...")
    metrics = evaluation.evaluate(model, features_data)
    
    print("Step 6: Registering model...")
    training.save_model(model, metrics)
    
    return model, metrics

if __name__ == "__main__":
    run_pipeline()
```

---

## 🤖 GitHub Actions ML Pipeline

```yaml
name: ML Training Pipeline

on:
  # Manual trigger
  workflow_dispatch:
  
  # Schedule: Every Sunday at midnight
  schedule:
    - cron: '0 0 * * 0'
  
  # On data changes
  push:
    paths:
      - 'data/**'

jobs:
  train:
    runs-on: ubuntu-latest
    
    steps:
      - uses: actions/checkout@v4
      
      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.11'
      
      - name: Install dependencies
        run: pip install -r requirements.txt
      
      - name: Run pipeline
        run: python pipeline.py
      
      - name: Upload model artifact
        uses: actions/upload-artifact@v4
        with:
          name: trained-model
          path: models/
```

---

## 📋 Best Practices

### 1. Make Steps Independent

```python
# Each step should work on its own
def process_data(input_path, output_path):
    data = pd.read_csv(input_path)
    processed = clean(data)
    processed.to_csv(output_path)
    return output_path
```

### 2. Log Everything

```python
import mlflow

with mlflow.start_run():
    mlflow.log_param("step", "training")
    mlflow.log_metric("rows_processed", len(data))
```

### 3. Handle Failures Gracefully

```python
try:
    model = train_model(data)
except Exception as e:
    logger.error(f"Training failed: {e}")
    send_alert(f"Pipeline failed at training step")
    raise
```

### 4. Version Your Pipeline

Keep pipeline code in version control alongside model code.

---

## ✅ Success Checklist

- [ ] Understand pipeline concepts
- [ ] Can create a simple Python pipeline
- [ ] Can run pipeline with GitHub Actions
- [ ] Understand scheduling
- [ ] Know best practices

---

## 🎓 What You Learned

1. **ML Pipelines** - Automated end-to-end workflows
2. **Pipeline steps** - Modular, reusable components
3. **GitHub Actions** - CI/CD for ML
4. **Scheduling** - Automated retraining

---

## 🔜 Next Steps

Move on to **Project 05: Model Deployment** to serve your models as APIs!
