# 📁 Project 01: ML Project Structure

## Why Structure Matters

**In simple terms:** A well-organized ML project is easier to understand, maintain, and collaborate on.

**Common Problems:**
- ❌ All code in one giant notebook
- ❌ Data files mixed with code
- ❌ No way to reproduce results
- ❌ "It worked on my machine!"

---

## 🎯 What You'll Learn

1. Standard ML project structure
2. Separating code, data, and models
3. Configuration management
4. Making projects reproducible

---

## 📁 Recommended Structure

```
my-ml-project/
├── data/
│   ├── raw/              # Original, immutable data
│   ├── processed/        # Cleaned, transformed data
│   └── external/         # Data from external sources
├── models/
│   ├── trained/          # Saved model files
│   └── predictions/      # Model outputs
├── notebooks/
│   ├── 01-exploration.ipynb
│   └── 02-training.ipynb
├── src/
│   ├── __init__.py
│   ├── data/             # Data loading/processing
│   │   ├── __init__.py
│   │   └── preprocess.py
│   ├── features/         # Feature engineering
│   │   ├── __init__.py
│   │   └── build_features.py
│   ├── models/           # Model training/prediction
│   │   ├── __init__.py
│   │   ├── train.py
│   │   └── predict.py
│   └── utils/            # Helper functions
│       ├── __init__.py
│       └── helpers.py
├── tests/                # Unit tests
│   └── test_preprocess.py
├── config/
│   └── config.yaml       # Configuration settings
├── requirements.txt      # Python dependencies
├── Makefile             # Common commands
├── README.md            # Project documentation
└── .gitignore           # Files to ignore in git
```

---

## 🚀 Getting Started

### Step 1: Create the Structure

```bash
# Create all directories
mkdir -p data/{raw,processed,external}
mkdir -p models/{trained,predictions}
mkdir -p notebooks
mkdir -p src/{data,features,models,utils}
mkdir -p tests
mkdir -p config

# Create empty __init__.py files
touch src/__init__.py
touch src/data/__init__.py
touch src/features/__init__.py
touch src/models/__init__.py
touch src/utils/__init__.py
```

### Step 2: Set Up Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate it
source venv/bin/activate  # Linux/Mac
# or
venv\Scripts\activate     # Windows

# Install dependencies
pip install -r requirements.txt
```

### Step 3: Use the Makefile

```makefile
# Makefile - Common commands

.PHONY: data train clean

# Process data
data:
	python src/data/preprocess.py

# Train model
train:
	python src/models/train.py

# Clean generated files
clean:
	rm -rf models/trained/*
	rm -rf data/processed/*

# Run tests
test:
	pytest tests/

# Install dependencies
install:
	pip install -r requirements.txt
```

Run commands:
```bash
make data     # Process data
make train    # Train model
make test     # Run tests
```

---

## 📝 Configuration Management

Use a config file to avoid hardcoding values:

```yaml
# config/config.yaml
data:
  raw_path: "data/raw"
  processed_path: "data/processed"
  train_file: "train.csv"
  test_file: "test.csv"

model:
  name: "random_forest"
  random_state: 42
  test_size: 0.2

training:
  epochs: 100
  learning_rate: 0.001
  batch_size: 32

paths:
  models: "models/trained"
  logs: "logs"
```

Load config in Python:
```python
import yaml

with open("config/config.yaml", "r") as f:
    config = yaml.safe_load(f)

# Use config values
data_path = config["data"]["raw_path"]
learning_rate = config["training"]["learning_rate"]
```

---

## ✅ Success Checklist

- [ ] Project structure created
- [ ] Virtual environment set up
- [ ] Dependencies in requirements.txt
- [ ] Config file for settings
- [ ] README explains the project
- [ ] .gitignore set up properly

---

## 🎓 What You Learned

1. **Standard structure** - Where to put code, data, models
2. **Virtual environments** - Isolated Python environments
3. **Makefiles** - Automate common tasks
4. **Configuration** - External config files
5. **Reproducibility** - Others can run your project

---

## 🔜 Next Steps

Move on to **Project 02: Experiment Tracking** to learn about MLflow!
