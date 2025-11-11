"""
Quick Demo of Chatbot Functionality
Run this to see example interactions without the full UI
"""

from energy_prediction_model import VehicleEnergyPredictor

def demo_chatbot():
    print("="*80)
    print("🤖 EV ENERGY CHATBOT DEMO")
    print("="*80)
    print("\nLoading models... (this may take a moment)")
    
    # Initialize predictor
    predictor = VehicleEnergyPredictor()
    predictor.load_data(sample_weeks=2)  # Use less data for demo
    predictor.preprocess_data()
    predictor.split_data()
    predictor.initialize_models()
    predictor.train_and_evaluate()
    
    print("\n✅ Models loaded successfully!")
    print("\n" + "="*80)
    print("EXAMPLE CHATBOT INTERACTIONS")
    print("="*80)
    
    # Example 1: Best Model
    print("\n" + "-"*80)
    print("👤 USER: What's the best model?")
    print("-"*80)
    best = min(predictor.results.items(), key=lambda x: x[1]['test_rmse'])
    print(f"""
🤖 ASSISTANT:
🏆 Best Performing Model: {best[0]}

Performance Metrics:
- Test RMSE: {best[1]['test_rmse']:.4f}
- Test MAE: {best[1]['test_mae']:.4f}
- Test R²: {best[1]['test_r2']:.4f}
- Overfitting Gap: {(best[1]['train_r2'] - best[1]['test_r2']):.4f}

This model achieves {best[1]['test_r2']*100:.1f}% accuracy in predicting energy consumption!
""")
    
    # Example 2: Model Comparison
    print("\n" + "-"*80)
    print("👤 USER: Compare the top 3 models")
    print("-"*80)
    top3 = sorted(predictor.results.items(), key=lambda x: x[1]['test_rmse'])[:3]
    print("\n🤖 ASSISTANT:")
    print("📊 Top 3 Models:\n")
    for i, (name, r) in enumerate(top3):
        print(f"{i+1}. {name}")
        print(f"   - RMSE: {r['test_rmse']:.4f}")
        print(f"   - R²: {r['test_r2']:.4f}")
        print()
    
    # Example 3: Dataset Info
    print("\n" + "-"*80)
    print("👤 USER: Tell me about the dataset")
    print("-"*80)
    print(f"""
🤖 ASSISTANT:
📊 Vehicle Energy Dataset (VED) Information

Current Session:
- Samples loaded: {len(predictor.X):,}
- Features used: {len(predictor.X.columns)}
- Training samples: {len(predictor.X_train):,}
- Test samples: {len(predictor.X_test):,}

Full Dataset:
- Total distance: ~374,000 miles
- Total vehicles: 383 personal cars
  - 264 Gasoline vehicles
  - 92 HEVs
  - 27 PHEV/EVs
- Location: Ann Arbor, Michigan, USA
- Duration: November 2017 - November 2018
""")
    
    # Example 4: EV Types
    print("\n" + "-"*80)
    print("👤 USER: What are the different vehicle types?")
    print("-"*80)
    print("""
🤖 ASSISTANT:
🚗 Vehicle Types in Dataset

1. Gasoline (ICE)
   - Traditional internal combustion engine
   - Uses only gasoline fuel
   - 264 vehicles in dataset

2. HEV (Hybrid Electric Vehicle)
   - Combines gas engine + electric motor
   - Cannot plug in to charge
   - Battery charged through regenerative braking
   - 92 vehicles in dataset

3. PHEV (Plug-in Hybrid)
   - Can charge battery from external source
   - Has both gas engine and electric motor
   - Can run on electric-only mode
   - 27 vehicles in dataset

4. EV (Electric Vehicle)
   - Fully electric, zero emissions
   - No gas engine
   - Must be plugged in to charge
   - 27 vehicles in dataset
""")
    
    # Example 5: Specific Model
    print("\n" + "-"*80)
    print("👤 USER: Tell me about Random Forest")
    print("-"*80)
    if 'Random Forest' in predictor.results:
        result = predictor.results['Random Forest']
        rank = sorted(predictor.results.items(), key=lambda x: x[1]['test_rmse']).index(('Random Forest', result)) + 1
        print(f"""
🤖 ASSISTANT:
📈 Random Forest Details

Performance Ranking: #{rank} out of {len(predictor.results)} models

Test Metrics:
- RMSE: {result['test_rmse']:.4f}
- MAE: {result['test_mae']:.4f}
- R² Score: {result['test_r2']:.4f}

Training Metrics:
- Train RMSE: {result['train_rmse']:.4f}
- Train R²: {result['train_r2']:.4f}

Overfitting Analysis:
- Gap: {(result['train_r2'] - result['test_r2']):.4f}
- Status: {'✅ Low' if (result['train_r2'] - result['test_r2']) < 0.05 else '⚠️ Moderate'}
""")
    
    print("\n" + "="*80)
    print("DEMO COMPLETE!")
    print("="*80)
    print("\nTo use the full interactive chatbot, run:")
    print("  streamlit run app.py")
    print("\nOr for standalone chatbot:")
    print("  streamlit run chatbot.py")
    print("\n" + "="*80)


if __name__ == "__main__":
    demo_chatbot()
