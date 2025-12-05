# Makefile for ML Project
# Run commands with: make <command>

.PHONY: setup data train evaluate test clean help

# Default target
help:
	@echo "Available commands:"
	@echo "  make setup     - Create virtual environment and install dependencies"
	@echo "  make data      - Process raw data"
	@echo "  make train     - Train the model"
	@echo "  make evaluate  - Evaluate the model"
	@echo "  make test      - Run unit tests"
	@echo "  make clean     - Remove generated files"
	@echo "  make all       - Run data, train, evaluate pipeline"

# Set up the project
setup:
	python -m venv venv
	. venv/bin/activate && pip install -r requirements.txt

# Process data
data:
	python src/data/preprocess.py

# Train model
train:
	python src/models/train.py

# Evaluate model
evaluate:
	python src/models/evaluate.py

# Run tests
test:
	pytest tests/ -v

# Clean up
clean:
	rm -rf models/trained/*
	rm -rf data/processed/*
	rm -rf __pycache__
	rm -rf .pytest_cache
	find . -name "*.pyc" -delete

# Full pipeline
all: data train evaluate
