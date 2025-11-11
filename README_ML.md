# Vehicle Energy Consumption Prediction

ML pipeline for predicting vehicle energy consumption using the VED dataset with multiple model comparison.

## Quick Start

### Option 1: Interactive Web Interface (Recommended)

1. **Install dependencies:**
```bash
pip install -r requirements.txt
```

2. **Launch the web app:**
```bash
streamlit run app.py
```
Or simply double-click `run_app.bat` on Windows

### Option 2: Command Line

```bash
python energy_prediction_model.py
```

## What It Does

The pipeline:
- Loads VED dynamic and static data
- Merges vehicle parameters with driving data
- Trains 10 different ML models:
  - Linear Regression
  - Ridge Regression
  - Lasso Regression
  - Decision Tree
  - Random Forest
  - Gradient Boosting
  - XGBoost
  - LightGBM
  - K-Nearest Neighbors
  - Support Vector Regression

- Evaluates each model using RMSE, MAE, and R² metrics
- Compares all models and identifies the best performer
- Generates visualizations and saves results

## Output Files

- `model_results.csv` - Detailed comparison of all models
- `model_comparison.png` - Visual comparison charts

## Customization

Edit `energy_prediction_model.py` to:
- Change `sample_weeks` parameter to use more/less data
- Modify feature selection in `preprocess_data()`
- Add more models in `initialize_models()`
- Adjust hyperparameters for each model

## Features Used

- Vehicle Speed
- Mass Air Flow (MAF)
- Engine RPM
- Absolute Load
- Outside Temperature
- AC/Heater Power
- Battery SOC
- Vehicle Weight
- Engine Type


## Web Interface Features

The interactive Streamlit app provides:

### 📊 Model Comparison Page
- View performance metrics for all 10 models side-by-side
- Visual charts comparing RMSE and R² scores
- Identify the best performing model instantly

### 🎯 Make Predictions Page
- **Switch between any of the 10 models** in real-time
- Two input modes:
  - Manual: Adjust sliders for vehicle parameters
  - Sample Data: Test on real data from the dataset
- Get instant predictions with model confidence metrics
- Visualize prediction results

### 🔍 Model Details Page
- Deep dive into any model's performance
- Actual vs Predicted scatter plots
- Residuals analysis
- Overfitting detection

## Available Models

All 10 models are trained and ready to use:
1. Linear Regression
2. Ridge Regression
3. Lasso Regression
4. Decision Tree
5. Random Forest ⭐ (Best performer)
6. Gradient Boosting
7. XGBoost
8. LightGBM
9. K-Nearest Neighbors
10. Support Vector Regression
