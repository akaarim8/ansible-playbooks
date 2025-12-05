#!/usr/bin/env python3
"""
Model Monitoring Script
Monitors model performance and data drift in production
"""

import pandas as pd
import numpy as np
import joblib
from datetime import datetime, timedelta
import json
import os

class ModelMonitor:
    """Monitor ML model performance and data quality"""
    
    def __init__(self, model_path, baseline_data_path=None):
        """Initialize monitor with model and baseline data"""
        self.model = joblib.load(model_path) if os.path.exists(model_path) else None
        self.baseline_data = None
        
        if baseline_data_path and os.path.exists(baseline_data_path):
            self.baseline_data = pd.read_csv(baseline_data_path)
            self.baseline_stats = self._calculate_statistics(self.baseline_data)
    
    def _calculate_statistics(self, data):
        """Calculate statistical properties of data"""
        return {
            'mean': data.mean().to_dict(),
            'std': data.std().to_dict(),
            'min': data.min().to_dict(),
            'max': data.max().to_dict()
        }
    
    def check_data_drift(self, current_data):
        """Check if current data has drifted from baseline"""
        if self.baseline_stats is None:
            return {"status": "no_baseline", "message": "No baseline data available"}
        
        current_stats = self._calculate_statistics(current_data)
        drift_detected = False
        drift_details = {}
        
        # Compare statistics
        for feature in self.baseline_stats['mean'].keys():
            if feature in current_stats['mean']:
                baseline_mean = self.baseline_stats['mean'][feature]
                current_mean = current_stats['mean'][feature]
                
                # Calculate drift score (simple example)
                drift_score = abs(current_mean - baseline_mean) / (self.baseline_stats['std'][feature] + 1e-6)
                
                if drift_score > 2.0:  # Threshold: 2 standard deviations
                    drift_detected = True
                    drift_details[feature] = {
                        'drift_score': drift_score,
                        'baseline_mean': baseline_mean,
                        'current_mean': current_mean
                    }
        
        return {
            'drift_detected': drift_detected,
            'details': drift_details,
            'timestamp': datetime.now().isoformat()
        }
    
    def monitor_predictions(self, predictions, actuals=None):
        """Monitor prediction distribution and accuracy"""
        results = {
            'timestamp': datetime.now().isoformat(),
            'prediction_count': len(predictions),
            'prediction_distribution': {}
        }
        
        # Calculate prediction distribution
        unique, counts = np.unique(predictions, return_counts=True)
        for val, count in zip(unique, counts):
            results['prediction_distribution'][int(val)] = {
                'count': int(count),
                'percentage': float(count / len(predictions) * 100)
            }
        
        # Calculate accuracy if actuals provided
        if actuals is not None:
            accuracy = np.mean(predictions == actuals)
            results['accuracy'] = float(accuracy)
            results['error_rate'] = float(1 - accuracy)
        
        return results
    
    def check_model_performance(self, X_test, y_test):
        """Check model performance metrics"""
        if self.model is None:
            return {"error": "Model not loaded"}
        
        from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
        
        predictions = self.model.predict(X_test)
        
        return {
            'accuracy': float(accuracy_score(y_test, predictions)),
            'precision': float(precision_score(y_test, predictions, average='weighted')),
            'recall': float(recall_score(y_test, predictions, average='weighted')),
            'f1_score': float(f1_score(y_test, predictions, average='weighted')),
            'timestamp': datetime.now().isoformat()
        }
    
    def generate_report(self, current_data, predictions=None, actuals=None):
        """Generate comprehensive monitoring report"""
        report = {
            'timestamp': datetime.now().isoformat(),
            'data_drift': self.check_data_drift(current_data)
        }
        
        if predictions is not None:
            report['predictions'] = self.monitor_predictions(predictions, actuals)
        
        return report

def main():
    """Example usage of model monitor"""
    print("=" * 50)
    print("Model Monitoring Example")
    print("=" * 50)
    
    # Initialize monitor (adjust paths as needed)
    monitor = ModelMonitor(
        model_path='models/model_latest.pkl',
        baseline_data_path='data/training_data.csv'
    )
    
    # Generate sample current data
    print("\nGenerating sample data...")
    np.random.seed(42)
    n_samples = 100
    current_data = pd.DataFrame(
        np.random.randn(n_samples, 5),
        columns=[f'feature_{i}' for i in range(5)]
    )
    
    # Check for data drift
    print("\nChecking for data drift...")
    drift_result = monitor.check_data_drift(current_data)
    print(json.dumps(drift_result, indent=2))
    
    # Monitor predictions (if model available)
    if monitor.model is not None:
        print("\nMonitoring predictions...")
        predictions = monitor.model.predict(current_data)
        actuals = np.random.randint(0, 2, len(predictions))  # Sample actuals
        
        pred_monitor = monitor.monitor_predictions(predictions, actuals)
        print(json.dumps(pred_monitor, indent=2))
    
    print("\n" + "=" * 50)
    print("Monitoring complete!")
    print("=" * 50)

if __name__ == "__main__":
    main()
