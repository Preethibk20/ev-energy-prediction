# 🚀 Quick Start Guide - EV Energy Chatbot

## Installation (5 minutes)

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Verify Data Files
Make sure you have these files in your project folder:
- `VED_DynamicData_Part1/` folder with CSV files
- `VED_DynamicData_Part2/` folder with CSV files
- `VED_Static_Data_ICE&HEV.xlsx`
- `VED_Static_Data_PHEV&EV.xlsx`

## Running the Application

### Option 1: Full App with Chatbot (Recommended)

**Windows:**
```bash
run_app.bat
```

**Mac/Linux:**
```bash
streamlit run app.py
```

Then open: http://localhost:8501

### Option 2: Standalone Chatbot

**Windows:**
```bash
run_chatbot.bat
```

**Mac/Linux:**
```bash
streamlit run chatbot.py
```

### Option 3: Quick Demo (No UI)

```bash
python demo_chatbot.py
```

## Using the Chatbot

### 1. Navigate to Chatbot Tab
In the main app, click **💬 AI Chatbot** in the sidebar navigation.

### 2. Ask Questions
Type your question in the chat input at the bottom. Examples:

**Model Questions:**
```
What's the best model?
Tell me about Random Forest
Compare XGBoost and LightGBM
```

**EV Information:**
```
What are the vehicle types?
Tell me about battery SOC
What affects energy efficiency?
```

**Dataset Info:**
```
Tell me about the dataset
How many samples do we have?
What features are used?
```

### 3. Use Quick Actions
Click the buttons in the right sidebar for instant answers:
- 🏆 Best Model
- 🚗 Vehicle Types
- 📊 Dataset Info
- 🔮 How to Predict
- ⚡ Efficiency Factors
- 🔋 Battery Info

## Features Overview

### 💬 AI Chatbot
- Natural language Q&A
- Model performance insights
- EV knowledge base
- Dataset statistics
- Prediction guidance

### 📊 Model Comparison
- Compare 9 ML models
- Visual performance charts
- Ranking and metrics
- Best model identification

### 🔮 Make Predictions
- Manual parameter input
- Sample data testing
- Real-time predictions
- Multiple model selection

### 🔍 Model Details
- Individual model analysis
- Actual vs Predicted plots
- Residuals analysis
- Overfitting detection

## Common Questions

### Q: How long does it take to load?
**A:** First load takes ~30 seconds to train models. After that, it's cached and loads instantly.

### Q: Can I use my own data?
**A:** Yes! Modify the `load_data()` function in `energy_prediction_model.py` to point to your CSV files.

### Q: Which model should I use?
**A:** Random Forest performs best (83.9% accuracy). Ask the chatbot "What's the best model?" for current stats.

### Q: How accurate are the predictions?
**A:** The best model achieves RMSE of 0.8995 and R² of 0.8387, meaning ~84% accuracy.

### Q: Can I add more models?
**A:** Yes! Add them in the `initialize_models()` function in `energy_prediction_model.py`.

## Troubleshooting

### Models not loading?
- Check that data files are in the correct location
- Ensure all dependencies are installed
- Try reducing `sample_weeks` parameter for faster loading

### Chatbot not responding?
- Wait for models to finish loading (check spinner)
- Refresh the browser page
- Check console for error messages

### Slow performance?
- Reduce `sample_weeks` in the code (default is 4)
- Close other browser tabs
- Use fewer models (comment out in `initialize_models()`)

## Tips for Best Experience

1. **Start with Quick Actions** - Use sidebar buttons to explore capabilities

2. **Ask Specific Questions** - "What's the RMSE of Random Forest?" works better than "Tell me about models"

3. **Use the Right Page** - Chatbot for questions, Predictions for actual forecasting

4. **Explore All Tabs** - Each page offers different insights

5. **Check Model Details** - Deep dive into individual model performance

## Next Steps

1. ✅ Run the app and explore the chatbot
2. ✅ Try making predictions with different parameters
3. ✅ Compare model performances
4. ✅ Read the full documentation in README.md
5. ✅ Check CHATBOT_GUIDE.md for advanced chatbot usage

## Need Help?

- **Chatbot Guide**: See `CHATBOT_GUIDE.md`
- **Full Documentation**: See `README.md`
- **ML Details**: See `README_ML.md`
- **Contributing**: See `CONTRIBUTING.md`

## Example Workflow

```
1. Start app → run_app.bat
2. Wait for models to load (~30 seconds)
3. Go to 💬 AI Chatbot tab
4. Click "🏆 Best Model" button
5. Ask: "Compare Random Forest and XGBoost"
6. Go to Make Predictions tab
7. Adjust sliders and click Predict
8. Go to Model Details to analyze results
```

---

**Ready to start? Run `run_app.bat` or `streamlit run app.py`!** 🚀
