# ML Pipelines

End-to-end automated pipelines for the complete ML lifecycle.

## What's Here

- `ml-pipeline.yml` - GitHub Actions workflow for complete ML pipeline

## Pipeline Stages

### 1. Data Validation
- Checks data quality
- Ensures required columns exist
- Validates data format

### 2. Model Training
- Trains model on latest data
- Saves model artifacts
- Tracks model version

### 3. Model Evaluation
- Tests model performance
- Checks if accuracy meets threshold
- Generates metrics

### 4. Deployment
- Builds Docker image
- Deploys to staging/production
- Updates API with new model

## How It Works

1. **Trigger**: Pipeline runs on:
   - Code push to main
   - Weekly schedule (retrain)
   - Manual trigger

2. **Execution**: Each stage runs sequentially
   - If one fails, pipeline stops
   - Only deploy if all checks pass

3. **Artifacts**: Models saved for 30 days
   - Can download for analysis
   - Versioned by commit SHA

## Customization

Edit `ml-pipeline.yml` to:
- Change accuracy threshold
- Add more validation steps
- Deploy to different environments
- Add notifications
- Include security scans

## Local Testing

Test pipeline steps locally:

```bash
# Validate data
python -c "import pandas as pd; df = pd.read_csv('data/processed/train.csv'); print('OK')"

# Train model
cd training && python train_model.py

# Evaluate
# Check metrics in models/ directory
```
