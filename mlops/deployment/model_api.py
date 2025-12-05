#!/usr/bin/env python3
"""
Model Deployment API
REST API for serving ML models in production
"""

from flask import Flask, request, jsonify
import joblib
import numpy as np
import os
from datetime import datetime

app = Flask(__name__)

# Global variable to store loaded model
model = None

def load_model(model_path='models/model_latest.pkl'):
    """Load the trained model"""
    global model
    if os.path.exists(model_path):
        model = joblib.load(model_path)
        print(f"Model loaded from {model_path}")
        return True
    else:
        print(f"Warning: Model file {model_path} not found!")
        return False

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'model_loaded': model is not None,
        'timestamp': datetime.now().isoformat()
    })

@app.route('/predict', methods=['POST'])
def predict():
    """Make predictions using the model"""
    if model is None:
        return jsonify({
            'error': 'Model not loaded. Please load a model first.'
        }), 500
    
    try:
        # Get JSON data from request
        data = request.get_json()
        
        # Extract features (adjust based on your model)
        # Example: expects features as a list
        features = data.get('features')
        
        if not features:
            return jsonify({
                'error': 'Missing "features" in request body'
            }), 400
        
        # Convert to numpy array and reshape if needed
        features_array = np.array(features).reshape(1, -1)
        
        # Make prediction
        prediction = model.predict(features_array)[0]
        
        # Get prediction probability (if available)
        if hasattr(model, 'predict_proba'):
            probability = model.predict_proba(features_array)[0].tolist()
        else:
            probability = None
        
        return jsonify({
            'prediction': int(prediction),
            'probability': probability,
            'timestamp': datetime.now().isoformat()
        })
        
    except Exception as e:
        return jsonify({
            'error': f'Prediction failed: {str(e)}'
        }), 500

@app.route('/predict/batch', methods=['POST'])
def predict_batch():
    """Make batch predictions"""
    if model is None:
        return jsonify({
            'error': 'Model not loaded'
        }), 500
    
    try:
        data = request.get_json()
        features_list = data.get('features_list', [])
        
        if not features_list:
            return jsonify({
                'error': 'Missing "features_list" in request body'
            }), 400
        
        # Convert to numpy array
        features_array = np.array(features_list)
        
        # Make predictions
        predictions = model.predict(features_array).tolist()
        
        return jsonify({
            'predictions': predictions,
            'count': len(predictions),
            'timestamp': datetime.now().isoformat()
        })
        
    except Exception as e:
        return jsonify({
            'error': f'Batch prediction failed: {str(e)}'
        }), 500

@app.route('/model/info', methods=['GET'])
def model_info():
    """Get information about the loaded model"""
    if model is None:
        return jsonify({
            'error': 'No model loaded'
        }), 404
    
    info = {
        'model_type': type(model).__name__,
        'loaded': True,
        'timestamp': datetime.now().isoformat()
    }
    
    # Add model-specific info if available
    if hasattr(model, 'n_estimators'):
        info['n_estimators'] = model.n_estimators
    if hasattr(model, 'max_depth'):
        info['max_depth'] = model.max_depth
    
    return jsonify(info)

def main():
    """Start the API server"""
    # Try to load model
    model_paths = [
        'models/model_latest.pkl',
        '../models/model_latest.pkl',
        'model.pkl'
    ]
    
    model_loaded = False
    for path in model_paths:
        if load_model(path):
            model_loaded = True
            break
    
    if not model_loaded:
        print("Warning: Starting server without a loaded model!")
        print("Use /predict endpoint will return an error until a model is loaded.")
    
    # Start Flask server
    print("Starting ML Model API server...")
    print("API endpoints:")
    print("  GET  /health - Health check")
    print("  POST /predict - Single prediction")
    print("  POST /predict/batch - Batch predictions")
    print("  GET  /model/info - Model information")
    print("\nServer running on http://localhost:5000")
    
    app.run(host='0.0.0.0', port=5000, debug=True)

if __name__ == '__main__':
    main()

# Example usage:
# 1. Start server: python model_api.py
# 2. Test health: curl http://localhost:5000/health
# 3. Make prediction:
#    curl -X POST http://localhost:5000/predict \
#         -H "Content-Type: application/json" \
#         -d '{"features": [1.0, 2.0, 3.0, 4.0, 5.0]}'
