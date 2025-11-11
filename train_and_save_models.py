"""
Script to train and save models to a single .pkl file
Run this once to create pre-trained models that can be shared on GitHub
"""

import pickle
import os
from energy_prediction_model import VehicleEnergyPredictor

def save_models_to_pkl():
    """Train models and save everything to a single .pkl file"""
    print("="*80)
    print("TRAINING AND SAVING MODELS TO PKL FILE")
    print("="*80)
    
    # Train models
    print("\n1. Training models (this takes ~30 seconds)...")
    predictor = VehicleEnergyPredictor()
    predictor.load_data(sample_weeks=4)
    predictor.preprocess_data()
    predictor.split_data()
    predictor.initialize_models()
    predictor.train_and_evaluate()
    
    print("\n2. Preparing data for saving...")
    
    # Prepare everything to save in one package
    models_package = {
        'models': {},
        'scaler': predictor.scaler,
        'feature_names': list(predictor.X.columns),
        'metadata': {}
    }
    
    # Save each model and its metadata
    for name, result in predictor.results.items():
        models_package['models'][name] = result['model']
        models_package['metadata'][name] = {
            'test_rmse': result['test_rmse'],
            'test_mae': result['test_mae'],
            'test_r2': result['test_r2'],
            'train_rmse': result['train_rmse'],
            'train_r2': result['train_r2']
        }
        print(f"   ✅ Packaged: {name}")
    
    # Save to single .pkl file
    filename = 'trained_models.pkl'
    print(f"\n3. Saving to: {filename}")
    
    with open(filename, 'wb') as f:
        pickle.dump(models_package, f)
    
    # Get file size
    file_size = os.path.getsize(filename) / (1024 * 1024)  # Convert to MB
    
    print("\n" + "="*80)
    print("✅ ALL MODELS SAVED SUCCESSFULLY!")
    print("="*80)
    print(f"\nFile: {filename}")
    print(f"Size: {file_size:.2f} MB")
    print(f"Models: {len(predictor.results)}")
    print(f"Features: {len(models_package['feature_names'])}")
    
    # Show best model
    best = min(predictor.results.items(), key=lambda x: x[1]['test_rmse'])
    print(f"\nBest Model: {best[0]}")
    print(f"  - RMSE: {best[1]['test_rmse']:.4f}")
    print(f"  - R²: {best[1]['test_r2']:.4f}")
    
    print("\n" + "="*80)
    print("NEXT STEPS:")
    print("="*80)
    print("1. Add 'trained_models.pkl' to your GitHub repository")
    print("2. Update app.py to load from this file (see load_models_from_pkl)")
    print("3. Users can run app WITHOUT downloading 2-3 GB dataset!")
    print("4. Models load instantly (no training needed)")
    print("\nNote: File size is ~10-50 MB (much smaller than dataset)")

def load_models_from_pkl(filename='trained_models.pkl'):
    """
    Load pre-trained models from .pkl file
    Returns a models_package dict with models, scaler, features, and metadata
    """
    print(f"Loading models from: {filename}")
    
    if not os.path.exists(filename):
        raise FileNotFoundError(f"Model file not found: {filename}")
    
    with open(filename, 'rb') as f:
        models_package = pickle.load(f)
    
    print(f"✅ Loaded {len(models_package['models'])} models")
    print(f"✅ Loaded scaler")
    print(f"✅ Loaded {len(models_package['feature_names'])} features")
    
    return models_package

if __name__ == "__main__":
    save_models_to_pkl()
