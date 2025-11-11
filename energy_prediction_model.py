"""
Vehicle Energy Consumption Prediction using VED Dataset
Compares multiple ML models for predicting fuel/energy consumption
"""

import pandas as pd
import numpy as np
import glob
import os
from pathlib import Path
import warnings
warnings.filterwarnings('ignore')

# ML Libraries
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
from sklearn.linear_model import LinearRegression, Ridge, Lasso
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.tree import DecisionTreeRegressor
from sklearn.svm import SVR
from sklearn.neighbors import KNeighborsRegressor
import xgboost as xgb
import lightgbm as lgb

import matplotlib.pyplot as plt
import seaborn as sns

class VehicleEnergyPredictor:
    def __init__(self, data_path='VED_DynamicData_Part1', static_data_ice='VED_Static_Data_ICE&HEV.xlsx', 
                 static_data_ev='VED_Static_Data_PHEV&EV.xlsx'):
        self.data_path = data_path
        self.static_data_ice = static_data_ice
        self.static_data_ev = static_data_ev
        self.models = {}
        self.results = {}
        self.scaler = StandardScaler()
        self.label_encoders = {}
        
    def load_data(self, sample_weeks=4):
        """Load dynamic and static data"""
        print("Loading VED dataset...")
        
        # Load dynamic data (sample first few weeks for faster processing)
        csv_files = sorted(glob.glob(os.path.join(self.data_path, '*.csv')))[:sample_weeks]
        print(f"Loading {len(csv_files)} week(s) of data...")
        
        dfs = []
        for file in csv_files:
            df = pd.read_csv(file)
            dfs.append(df)
        
        dynamic_data = pd.concat(dfs, ignore_index=True)
        print(f"Dynamic data shape: {dynamic_data.shape}")
        
        # Load static data
        static_ice = pd.read_excel(self.static_data_ice)
        static_ev = pd.read_excel(self.static_data_ev)
        static_data = pd.concat([static_ice, static_ev], ignore_index=True)
        print(f"Static data shape: {static_data.shape}")
        
        # Merge dynamic and static data
        self.data = dynamic_data.merge(static_data, on='VehId', how='left')
        print(f"Merged data shape: {self.data.shape}")
        
        return self.data
    
    def preprocess_data(self):
        """Clean and prepare data for modeling"""
        print("\nPreprocessing data...")
        
        df = self.data.copy()
        
        # Define target variable (Fuel Rate for ICE/HEV, Battery Power for EV/PHEV)
        # For simplicity, we'll use Fuel Rate as primary target
        df['Energy_Consumption'] = df['Fuel Rate[L/hr]'].fillna(0)
        
        # For EVs, calculate battery power consumption
        df['Battery_Power'] = (df['HV Battery Current[A]'] * df['HV Battery Voltage[V]'] / 1000).fillna(0)
        
        # Use combined energy metric
        df['Energy_Consumption'] = df['Energy_Consumption'] + df['Battery_Power'] * 0.1  # Normalize scale
        
        # Select features
        feature_cols = [
            'Vehicle Speed[km/h]',
            'MAF[g/sec]',
            'Engine RPM[RPM]',
            'Absolute Load[%]',
            'Outside Air Temperature[DegC]',
            'Air Conditioning Power[kW]',
            'Heater Power[Watts]',
            'HV Battery SOC[%]',
            'Generalized_Weight[lb]',
            'EngineType'
        ]
        
        # Handle missing values
        for col in feature_cols:
            if col in df.columns:
                if df[col].dtype == 'object':
                    df[col].fillna('Unknown', inplace=True)
                else:
                    df[col].fillna(df[col].median(), inplace=True)
        
        # Encode categorical variables
        if 'EngineType' in df.columns:
            le = LabelEncoder()
            df['EngineType_Encoded'] = le.fit_transform(df['EngineType'].astype(str))
            self.label_encoders['EngineType'] = le
            feature_cols.remove('EngineType')
            feature_cols.append('EngineType_Encoded')
        
        # Remove rows with missing target
        df = df[df['Energy_Consumption'] > 0].copy()
        
        # Select final features and target
        available_features = [col for col in feature_cols if col in df.columns]
        self.X = df[available_features]
        self.y = df['Energy_Consumption']
        
        print(f"Features: {available_features}")
        print(f"Dataset size: {len(self.X)} samples")
        print(f"Target range: {self.y.min():.2f} - {self.y.max():.2f}")
        
        return self.X, self.y

    
    def split_data(self, test_size=0.2, random_state=42):
        """Split data into train and test sets"""
        self.X_train, self.X_test, self.y_train, self.y_test = train_test_split(
            self.X, self.y, test_size=test_size, random_state=random_state
        )
        
        # Scale features
        self.X_train_scaled = self.scaler.fit_transform(self.X_train)
        self.X_test_scaled = self.scaler.transform(self.X_test)
        
        print(f"\nTrain set: {len(self.X_train)} samples")
        print(f"Test set: {len(self.X_test)} samples")
        
    def initialize_models(self):
        """Initialize all models for comparison"""
        self.models = {
            'Linear Regression': LinearRegression(),
            'Ridge Regression': Ridge(alpha=1.0),
            'Lasso Regression': Lasso(alpha=0.1),
            'Decision Tree': DecisionTreeRegressor(max_depth=10, random_state=42),
            'Random Forest': RandomForestRegressor(n_estimators=100, max_depth=10, random_state=42, n_jobs=-1),
            'Gradient Boosting': GradientBoostingRegressor(n_estimators=100, max_depth=5, random_state=42),
            'XGBoost': xgb.XGBRegressor(n_estimators=100, max_depth=5, learning_rate=0.1, random_state=42, n_jobs=-1),
            'LightGBM': lgb.LGBMRegressor(n_estimators=100, max_depth=5, learning_rate=0.1, random_state=42, verbose=-1),
            'K-Nearest Neighbors': KNeighborsRegressor(n_neighbors=5, n_jobs=-1)
        }
        print(f"\nInitialized {len(self.models)} models")
        
    def train_and_evaluate(self):
        """Train all models and evaluate performance"""
        print("\n" + "="*80)
        print("TRAINING AND EVALUATING MODELS")
        print("="*80)
        
        for name, model in self.models.items():
            print(f"\n{name}...")
            
            # Train
            model.fit(self.X_train_scaled, self.y_train)
            
            # Predict
            y_train_pred = model.predict(self.X_train_scaled)
            y_test_pred = model.predict(self.X_test_scaled)
            
            # Evaluate
            train_rmse = np.sqrt(mean_squared_error(self.y_train, y_train_pred))
            test_rmse = np.sqrt(mean_squared_error(self.y_test, y_test_pred))
            train_mae = mean_absolute_error(self.y_train, y_train_pred)
            test_mae = mean_absolute_error(self.y_test, y_test_pred)
            train_r2 = r2_score(self.y_train, y_train_pred)
            test_r2 = r2_score(self.y_test, y_test_pred)
            
            self.results[name] = {
                'model': model,
                'train_rmse': train_rmse,
                'test_rmse': test_rmse,
                'train_mae': train_mae,
                'test_mae': test_mae,
                'train_r2': train_r2,
                'test_r2': test_r2,
                'predictions': y_test_pred
            }
            
            print(f"  Train RMSE: {train_rmse:.4f} | Test RMSE: {test_rmse:.4f}")
            print(f"  Train MAE:  {train_mae:.4f} | Test MAE:  {test_mae:.4f}")
            print(f"  Train R²:   {train_r2:.4f} | Test R²:   {test_r2:.4f}")
    
    def compare_models(self):
        """Generate comparison report"""
        print("\n" + "="*80)
        print("MODEL COMPARISON SUMMARY")
        print("="*80)
        
        comparison_df = pd.DataFrame({
            'Model': list(self.results.keys()),
            'Test RMSE': [self.results[m]['test_rmse'] for m in self.results],
            'Test MAE': [self.results[m]['test_mae'] for m in self.results],
            'Test R²': [self.results[m]['test_r2'] for m in self.results],
            'Train RMSE': [self.results[m]['train_rmse'] for m in self.results],
            'Train R²': [self.results[m]['train_r2'] for m in self.results]
        })
        
        comparison_df = comparison_df.sort_values('Test RMSE')
        print("\n" + comparison_df.to_string(index=False))
        
        # Best model
        best_model_name = comparison_df.iloc[0]['Model']
        print(f"\n🏆 Best Model: {best_model_name}")
        print(f"   Test RMSE: {comparison_df.iloc[0]['Test RMSE']:.4f}")
        print(f"   Test R²: {comparison_df.iloc[0]['Test R²']:.4f}")
        
        return comparison_df
    
    def visualize_results(self, save_path='model_comparison.png'):
        """Create visualization of model performance"""
        fig, axes = plt.subplots(2, 2, figsize=(15, 12))
        
        # Prepare data
        models = list(self.results.keys())
        test_rmse = [self.results[m]['test_rmse'] for m in models]
        test_mae = [self.results[m]['test_mae'] for m in models]
        test_r2 = [self.results[m]['test_r2'] for m in models]
        
        # 1. RMSE Comparison
        axes[0, 0].barh(models, test_rmse, color='steelblue')
        axes[0, 0].set_xlabel('RMSE (Lower is Better)')
        axes[0, 0].set_title('Model Comparison - RMSE')
        axes[0, 0].invert_yaxis()
        
        # 2. R² Comparison
        axes[0, 1].barh(models, test_r2, color='forestgreen')
        axes[0, 1].set_xlabel('R² Score (Higher is Better)')
        axes[0, 1].set_title('Model Comparison - R² Score')
        axes[0, 1].invert_yaxis()
        
        # 3. MAE Comparison
        axes[1, 0].barh(models, test_mae, color='coral')
        axes[1, 0].set_xlabel('MAE (Lower is Better)')
        axes[1, 0].set_title('Model Comparison - MAE')
        axes[1, 0].invert_yaxis()
        
        # 4. Actual vs Predicted (Best Model)
        best_model = min(self.results.items(), key=lambda x: x[1]['test_rmse'])
        best_name = best_model[0]
        best_preds = best_model[1]['predictions']
        
        axes[1, 1].scatter(self.y_test, best_preds, alpha=0.5, s=10)
        axes[1, 1].plot([self.y_test.min(), self.y_test.max()], 
                        [self.y_test.min(), self.y_test.max()], 
                        'r--', lw=2)
        axes[1, 1].set_xlabel('Actual Energy Consumption')
        axes[1, 1].set_ylabel('Predicted Energy Consumption')
        axes[1, 1].set_title(f'Actual vs Predicted - {best_name}')
        
        plt.tight_layout()
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"\n📊 Visualization saved to: {save_path}")
        plt.close()
    
    def save_results(self, filename='model_results.csv'):
        """Save comparison results to CSV"""
        comparison_df = pd.DataFrame({
            'Model': list(self.results.keys()),
            'Test_RMSE': [self.results[m]['test_rmse'] for m in self.results],
            'Test_MAE': [self.results[m]['test_mae'] for m in self.results],
            'Test_R2': [self.results[m]['test_r2'] for m in self.results],
            'Train_RMSE': [self.results[m]['train_rmse'] for m in self.results],
            'Train_R2': [self.results[m]['train_r2'] for m in self.results]
        })
        comparison_df.to_csv(filename, index=False)
        print(f"💾 Results saved to: {filename}")
    
    def run_full_pipeline(self, sample_weeks=4):
        """Execute complete ML pipeline"""
        print("="*80)
        print("VEHICLE ENERGY CONSUMPTION PREDICTION PIPELINE")
        print("="*80)
        
        # Load data
        self.load_data(sample_weeks=sample_weeks)
        
        # Preprocess
        self.preprocess_data()
        
        # Split data
        self.split_data()
        
        # Initialize models
        self.initialize_models()
        
        # Train and evaluate
        self.train_and_evaluate()
        
        # Compare models
        comparison_df = self.compare_models()
        
        # Visualize
        self.visualize_results()
        
        # Save results
        self.save_results()
        
        print("\n" + "="*80)
        print("✅ PIPELINE COMPLETED SUCCESSFULLY")
        print("="*80)
        
        return comparison_df


if __name__ == "__main__":
    # Initialize predictor
    predictor = VehicleEnergyPredictor()
    
    # Run full pipeline (use sample_weeks=4 for faster testing, increase for more data)
    results = predictor.run_full_pipeline(sample_weeks=4)
