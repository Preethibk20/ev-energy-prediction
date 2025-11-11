# 🚗⚡ EV Energy Prediction with AI Chatbot

An interactive machine learning application for predicting vehicle energy consumption using the Vehicle Energy Dataset (VED), featuring an AI-powered chatbot assistant.

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![License](https://img.shields.io/badge/license-Apache%202.0-green.svg)
![ML Models](https://img.shields.io/badge/models-9-orange.svg)

## ✨ Features

### 🤖 AI Chatbot Assistant
- Natural language Q&A interface
- Ask about ML models, EVs, predictions, and dataset
- 13+ Quick Action buttons for instant answers
- Comprehensive EV knowledge base (charging, costs, range, etc.)

### 📊 ML Model Comparison
- 9 trained models (Random Forest, XGBoost, LightGBM, etc.)
- Visual performance comparison
- Real-time metrics (RMSE, MAE, R²)
- Best model: Random Forest (83.9% accuracy)

### 🔮 Energy Prediction
- Manual input with sliders
- Sample data testing
- Switch between models
- Instant predictions

### 📈 Advanced Analytics
- Actual vs Predicted plots
- Residuals analysis
- Overfitting detection
- Model performance visualization

## 🚀 Quick Start

### 1. Clone Repository
```bash
git clone https://github.com/yourusername/ev-energy-prediction.git
cd ev-energy-prediction
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Download Dataset

**⚠️ IMPORTANT: Dataset files are NOT included in this repository due to size.**

Download the VED dataset separately:

**Option A: Direct Download**
1. Visit [VED Dataset Repository](https://github.com/gsoh/VED)
2. Download the following files:
   - `VED_DynamicData_Part1.zip` (contains weekly CSV files)
   - `VED_DynamicData_Part2.zip` (contains more weekly CSV files)
   - `VED_Static_Data_ICE&HEV.xlsx`
   - `VED_Static_Data_PHEV&EV.xlsx`
3. Extract ZIP files to create folders in project root:
   ```
   ev-energy-prediction/
   ├── VED_DynamicData_Part1/
   │   ├── 2017-11-06.csv
   │   ├── 2017-11-13.csv
   │   └── ... (22 CSV files)
   ├── VED_DynamicData_Part2/
   │   └── ... (32 CSV files)
   ├── VED_Static_Data_ICE&HEV.xlsx
   └── VED_Static_Data_PHEV&EV.xlsx
   ```

**Option B: Use Sample Data (Quick Test)**
For testing without full dataset:
- The app will work with just a few CSV files
- Copy 2-4 CSV files from Part1 to test
- Full dataset needed for best results

**Dataset Info:**
- Total size: ~2-3 GB
- 54 weeks of driving data
- 374,000 miles covered
- 383 vehicles

### 4. Run Application
```bash
# Windows
python -m streamlit run app.py

# Mac/Linux
streamlit run app.py
```

Open browser to: **http://localhost:8501**

### 5. Test Installation (Optional)
```bash
python test_chatbot.py
```

## 💬 Using the Chatbot

Navigate to the **💬 AI Chatbot** tab and try:

**Model Questions:**
- "What's the best model?"
- "Compare Random Forest and XGBoost"
- "Tell me about LightGBM"

**EV Information:**
- "What are the vehicle types?"
- "Tell me about EV charging"
- "How much do EVs cost?"
- "What's the range of EVs?"
- "Show me popular EVs"

**Dataset Info:**
- "Tell me about the dataset"
- "What features are used?"
- "How many samples?"

**Or use Quick Action buttons** in the sidebar!

## 📊 Dataset

**Vehicle Energy Dataset (VED)**
- 374,000 miles of real-world driving data
- 383 vehicles (264 Gas, 92 HEV, 27 PHEV/EV)
- Location: Ann Arbor, Michigan, USA
- Duration: November 2017 - November 2018

**Citation:**
```
Geunseob (GS) Oh, David J. LeBlanc, Huei Peng
"Vehicle Energy Dataset (VED), A Large-scale Dataset for Vehicle Energy Consumption Research"
IEEE Transactions on Intelligent Transportation Systems, 2020
DOI: 10.1109/TITS.2020.3035596
```

## 🤖 ML Models

| Rank | Model | RMSE | R² Score |
|------|-------|------|----------|
| 🥇 | Random Forest | 0.8995 | 0.8387 |
| 🥈 | K-Nearest Neighbors | 0.9129 | 0.8338 |
| 🥉 | LightGBM | 0.9144 | 0.8333 |
| 4 | Gradient Boosting | 0.9146 | 0.8332 |
| 5 | XGBoost | 0.9187 | 0.8317 |
| 6 | Decision Tree | 0.9337 | 0.8262 |
| 7 | Ridge Regression | 1.6727 | 0.4422 |
| 8 | Linear Regression | 1.6727 | 0.4422 |
| 9 | Lasso Regression | 1.7040 | 0.4211 |

## 📁 Project Structure

```
├── app.py                          # Main Streamlit application
├── chatbot.py                      # Standalone chatbot interface
├── energy_prediction_model.py      # ML model training pipeline
├── test_chatbot.py                 # Test functionality
├── demo_chatbot.py                 # Demo without UI
├── test_model.py                   # Quick model test
├── requirements.txt                # Python dependencies
├── run_app.bat                     # Windows launcher
├── run_chatbot.bat                 # Chatbot launcher
├── README.md                       # This file
├── QUICK_START.md                  # Quick setup guide
├── CHATBOT_GUIDE.md                # Detailed chatbot guide
├── CHATBOT_README.md               # Chatbot overview
├── START_HERE.md                   # Getting started
├── ARCHITECTURE.md                 # System architecture
├── README_ML.md                    # ML details
├── CONTRIBUTING.md                 # Contribution guidelines
├── CHANGELOG.md                    # Version history
├── LICENSE                         # Apache 2.0
└── .gitignore                      # Git ignore rules
```

## 🎯 Usage Examples

### Command Line Training
```bash
python energy_prediction_model.py
```

### Standalone Chatbot
```bash
streamlit run chatbot.py
```

### Demo Mode
```bash
python demo_chatbot.py
```

## 🔧 Configuration

### Adjust Training Data
Edit `app.py` or `energy_prediction_model.py`:
```python
predictor.load_data(sample_weeks=8)  # Default: 4
```

### Add Custom Models
Edit `energy_prediction_model.py`:
```python
def initialize_models(self):
    self.models['Your Model'] = YourModelClass(params)
```

## 📚 Documentation

- **[QUICK_START.md](QUICK_START.md)** - 5-minute setup guide
- **[START_HERE.md](START_HERE.md)** - Complete getting started
- **[CHATBOT_README.md](CHATBOT_README.md)** - Chatbot overview
- **[CHATBOT_GUIDE.md](CHATBOT_GUIDE.md)** - Detailed chatbot usage
- **[ARCHITECTURE.md](ARCHITECTURE.md)** - Technical architecture
- **[README_ML.md](README_ML.md)** - ML model details
- **[CONTRIBUTING.md](CONTRIBUTING.md)** - How to contribute

## 🛠️ Requirements

- Python 3.8+
- pandas >= 1.5.0
- numpy >= 1.23.0
- scikit-learn >= 1.2.0
- xgboost >= 1.7.0
- lightgbm >= 3.3.0
- matplotlib >= 3.6.0
- seaborn >= 0.12.0
- streamlit >= 1.28.0
- openpyxl >= 3.0.0

## 🤝 Contributing

Contributions are welcome! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for details.

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Open a Pull Request

## 📝 License

This project is licensed under the Apache License 2.0 - see [LICENSE](LICENSE) file for details.

The VED dataset is also licensed under Apache License 2.0.

## 🙏 Acknowledgments

- **VED Dataset**: Geunseob (GS) Oh, David J. LeBlanc, Huei Peng - University of Michigan
- **Paper**: [Vehicle Energy Dataset (VED)](https://doi.org/10.1109/TITS.2020.3035596)
- Built with Streamlit, scikit-learn, XGBoost, and LightGBM

## 📧 Support

- **Issues**: [GitHub Issues](https://github.com/yourusername/ev-energy-prediction/issues)
- **Documentation**: See docs folder
- **Dataset**: [VED GitHub](https://github.com/gsoh/VED)

## 🌟 Star History

If you find this project useful, please consider giving it a star! ⭐

---

**Made with ❤️ for EV enthusiasts and ML practitioners**
