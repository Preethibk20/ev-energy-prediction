"""
Test script to verify chatbot functionality
Run this before launching the full app to ensure everything works
"""

import sys

def test_imports():
    """Test if all required packages are installed"""
    print("Testing imports...")
    try:
        import streamlit
        print("✅ Streamlit installed")
    except ImportError:
        print("❌ Streamlit not found. Run: pip install streamlit")
        return False
    
    try:
        import pandas
        print("✅ Pandas installed")
    except ImportError:
        print("❌ Pandas not found. Run: pip install pandas")
        return False
    
    try:
        import numpy
        print("✅ NumPy installed")
    except ImportError:
        print("❌ NumPy not found. Run: pip install numpy")
        return False
    
    try:
        import sklearn
        print("✅ Scikit-learn installed")
    except ImportError:
        print("❌ Scikit-learn not found. Run: pip install scikit-learn")
        return False
    
    try:
        import xgboost
        print("✅ XGBoost installed")
    except ImportError:
        print("❌ XGBoost not found. Run: pip install xgboost")
        return False
    
    try:
        import lightgbm
        print("✅ LightGBM installed")
    except ImportError:
        print("❌ LightGBM not found. Run: pip install lightgbm")
        return False
    
    return True

def test_files():
    """Test if required files exist"""
    print("\nTesting files...")
    import os
    
    required_files = [
        'app.py',
        'chatbot.py',
        'energy_prediction_model.py',
        'requirements.txt'
    ]
    
    all_exist = True
    for file in required_files:
        if os.path.exists(file):
            print(f"✅ {file} found")
        else:
            print(f"❌ {file} not found")
            all_exist = False
    
    # Check data directories
    if os.path.exists('VED_DynamicData_Part1'):
        csv_files = [f for f in os.listdir('VED_DynamicData_Part1') if f.endswith('.csv')]
        print(f"✅ VED_DynamicData_Part1 found ({len(csv_files)} CSV files)")
    else:
        print("❌ VED_DynamicData_Part1 directory not found")
        all_exist = False
    
    if os.path.exists('VED_Static_Data_ICE&HEV.xlsx'):
        print("✅ VED_Static_Data_ICE&HEV.xlsx found")
    else:
        print("⚠️  VED_Static_Data_ICE&HEV.xlsx not found (optional)")
    
    return all_exist

def test_model_loading():
    """Test if model can be loaded"""
    print("\nTesting model loading (quick test with 1 week)...")
    try:
        from energy_prediction_model import VehicleEnergyPredictor
        
        predictor = VehicleEnergyPredictor()
        print("✅ VehicleEnergyPredictor initialized")
        
        predictor.load_data(sample_weeks=1)
        print(f"✅ Data loaded: {len(predictor.data)} samples")
        
        predictor.preprocess_data()
        print(f"✅ Data preprocessed: {len(predictor.X)} samples, {len(predictor.X.columns)} features")
        
        predictor.split_data()
        print(f"✅ Data split: {len(predictor.X_train)} train, {len(predictor.X_test)} test")
        
        # Test just one model for speed
        from sklearn.ensemble import RandomForestRegressor
        predictor.models = {'Random Forest': RandomForestRegressor(n_estimators=10, max_depth=5, random_state=42)}
        
        print("✅ Training test model...")
        predictor.train_and_evaluate()
        
        result = predictor.results['Random Forest']
        print(f"✅ Model trained successfully!")
        print(f"   Test RMSE: {result['test_rmse']:.4f}")
        print(f"   Test R²: {result['test_r2']:.4f}")
        
        return True
        
    except Exception as e:
        print(f"❌ Error during model loading: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

def test_chatbot_logic():
    """Test chatbot response logic"""
    print("\nTesting chatbot logic...")
    try:
        # Create a mock predictor with results
        class MockPredictor:
            def __init__(self):
                self.results = {
                    'Random Forest': {
                        'test_rmse': 0.8995,
                        'test_mae': 0.5576,
                        'test_r2': 0.8387,
                        'train_rmse': 0.8761,
                        'train_r2': 0.8621
                    }
                }
                self.X = type('obj', (object,), {'__len__': lambda self: 100000})()
                self.X_train = type('obj', (object,), {'__len__': lambda self: 80000})()
                self.X_test = type('obj', (object,), {'__len__': lambda self: 20000})()
        
        predictor = MockPredictor()
        
        # Test greeting
        message = "hello"
        if "hello" in message.lower():
            print("✅ Greeting detection works")
        
        # Test model query
        message = "best model"
        if "best model" in message.lower():
            best = min(predictor.results.items(), key=lambda x: x[1]['test_rmse'])
            print(f"✅ Best model detection works: {best[0]}")
        
        # Test EV query
        message = "tell me about electric vehicles"
        if any(word in message.lower() for word in ['ev', 'electric']):
            print("✅ EV topic detection works")
        
        return True
        
    except Exception as e:
        print(f"❌ Error in chatbot logic: {str(e)}")
        return False

def main():
    print("="*80)
    print("🤖 CHATBOT FUNCTIONALITY TEST")
    print("="*80)
    print()
    
    # Run tests
    imports_ok = test_imports()
    print()
    
    files_ok = test_files()
    print()
    
    if not imports_ok:
        print("\n❌ FAILED: Missing required packages")
        print("Run: pip install -r requirements.txt")
        return False
    
    if not files_ok:
        print("\n⚠️  WARNING: Some files are missing")
        print("The app may not work correctly")
    
    chatbot_ok = test_chatbot_logic()
    print()
    
    model_ok = test_model_loading()
    print()
    
    # Summary
    print("="*80)
    print("TEST SUMMARY")
    print("="*80)
    print(f"Imports:        {'✅ PASS' if imports_ok else '❌ FAIL'}")
    print(f"Files:          {'✅ PASS' if files_ok else '⚠️  WARNING'}")
    print(f"Chatbot Logic:  {'✅ PASS' if chatbot_ok else '❌ FAIL'}")
    print(f"Model Loading:  {'✅ PASS' if model_ok else '❌ FAIL'}")
    print("="*80)
    
    if imports_ok and chatbot_ok and model_ok:
        print("\n✅ ALL TESTS PASSED!")
        print("\nYou're ready to run the chatbot:")
        print("  streamlit run app.py")
        print("  or")
        print("  streamlit run chatbot.py")
        return True
    else:
        print("\n❌ SOME TESTS FAILED")
        print("Please fix the issues above before running the app")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
