#!/usr/bin/env python3
"""
Model Monitoring Script
Monitors model performance in production and detects drift.
"""

import pandas as pd
import numpy as np
import json
from datetime import datetime, timedelta
from pathlib import Path

class ModelMonitor:
    """Monitor ML model performance and data drift."""
    
    def __init__(self, model_path, baseline_data_path, metrics_dir='metrics'):
        self.model_path = model_path
        self.baseline_data_path = baseline_data_path
        self.metrics_dir = Path(metrics_dir)
        self.metrics_dir.mkdir(exist_ok=True)
        
        # Load baseline statistics
        self.baseline_stats = self._load_baseline_stats()
    
    def _load_baseline_stats(self):
        """Load baseline statistics from training data."""
        print(f"Loading baseline stats from {self.baseline_data_path}...")
        baseline_df = pd.read_csv(self.baseline_data_path)
        
        stats = {
            'mean': baseline_df.mean().to_dict(),
            'std': baseline_df.std().to_dict(),
            'min': baseline_df.min().to_dict(),
            'max': baseline_df.max().to_dict()
        }
        
        return stats
    
    def check_data_drift(self, current_data):
        """
        Check if current data has drifted from baseline.
        
        Returns:
            dict: Drift detection results
        """
        print("Checking for data drift...")
        
        drift_results = {}
        
        for column in self.baseline_stats['mean'].keys():
            if column in current_data.columns:
                baseline_mean = self.baseline_stats['mean'][column]
                baseline_std = self.baseline_stats['std'][column]
                current_mean = current_data[column].mean()
                
                # Calculate z-score
                z_score = abs((current_mean - baseline_mean) / baseline_std) if baseline_std > 0 else 0
                
                # Flag drift if z-score > 3 (3 standard deviations)
                is_drifted = z_score > 3
                
                drift_results[column] = {
                    'baseline_mean': float(baseline_mean),
                    'current_mean': float(current_mean),
                    'z_score': float(z_score),
                    'drifted': is_drifted
                }
        
        return drift_results
    
    def calculate_prediction_stats(self, predictions):
        """Calculate statistics on predictions."""
        stats = {
            'count': len(predictions),
            'mean': float(np.mean(predictions)),
            'std': float(np.std(predictions)),
            'min': float(np.min(predictions)),
            'max': float(np.max(predictions)),
            'timestamp': datetime.now().isoformat()
        }
        return stats
    
    def save_metrics(self, metrics, filename=None):
        """Save metrics to file."""
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"metrics_{timestamp}.json"
        
        filepath = self.metrics_dir / filename
        
        with open(filepath, 'w') as f:
            json.dump(metrics, f, indent=2)
        
        print(f"Metrics saved to {filepath}")
    
    def generate_report(self, drift_results, prediction_stats):
        """Generate monitoring report."""
        report = {
            'timestamp': datetime.now().isoformat(),
            'data_drift': drift_results,
            'prediction_stats': prediction_stats,
            'alerts': []
        }
        
        # Check for alerts
        drifted_features = [
            feature for feature, result in drift_results.items()
            if result['drifted']
        ]
        
        if drifted_features:
            report['alerts'].append({
                'type': 'data_drift',
                'severity': 'high',
                'message': f"Data drift detected in: {', '.join(drifted_features)}",
                'features': drifted_features
            })
        
        # Check prediction distribution
        if prediction_stats['mean'] < 0 or prediction_stats['mean'] > 1:
            report['alerts'].append({
                'type': 'unusual_predictions',
                'severity': 'medium',
                'message': f"Unusual prediction mean: {prediction_stats['mean']}"
            })
        
        return report

def main():
    """Example usage of model monitor."""
    print("=" * 50)
    print("Model Monitoring")
    print("=" * 50)
    
    # Initialize monitor
    monitor = ModelMonitor(
        model_path='../models/model_latest.pkl',
        baseline_data_path='../data/processed/train.csv'
    )
    
    # Example: Check drift on new data
    # In production, this would come from your API logs
    current_data = pd.read_csv('../data/processed/current.csv')
    
    # Check for drift
    drift_results = monitor.check_data_drift(current_data)
    
    # Example predictions (in production, collect from API)
    example_predictions = np.random.rand(100)
    prediction_stats = monitor.calculate_prediction_stats(example_predictions)
    
    # Generate report
    report = monitor.generate_report(drift_results, prediction_stats)
    
    # Save report
    monitor.save_metrics(report, 'monitoring_report.json')
    
    # Print alerts
    if report['alerts']:
        print("\n⚠️  ALERTS:")
        for alert in report['alerts']:
            print(f"  [{alert['severity'].upper()}] {alert['message']}")
    else:
        print("\n✅ No alerts - model performing normally")
    
    print("\n" + "=" * 50)

if __name__ == "__main__":
    main()
