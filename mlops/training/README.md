# Model Training

Automated scripts for training machine learning models.

## What's Here

- `train_model.py` - Main training script
- `requirements.txt` - Python dependencies

## How to Use

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Prepare Your Data

Place your training data in `../data/processed/train.csv`

The CSV should have:
- Features (input columns)
- Target column (what you're predicting)

### 3. Run Training

```bash
python train_model.py
```

This will:
1. Load your data
2. Split into train/test sets
3. Train a model
4. Evaluate performance
5. Save the model

### 4. Check Results

Models are saved in `../models/` with:
- Model file (`.pkl`)
- Metrics file (`.json`)

## Customization

Edit `train_model.py` to:
- Change the model type (Random Forest, XGBoost, etc.)
- Adjust hyperparameters
- Add more metrics
- Change data preprocessing

## Next Steps

After training, deploy your model using the `deployment/` scripts.
