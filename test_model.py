"""
Quick test script to verify the ML pipeline works
"""

from energy_prediction_model import VehicleEnergyPredictor

# Initialize and run with just 2 weeks of data for quick testing
predictor = VehicleEnergyPredictor()
results = predictor.run_full_pipeline(sample_weeks=2)

print("\n✅ Test completed! Check model_results.csv and model_comparison.png")
