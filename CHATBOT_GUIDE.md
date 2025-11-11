# 🤖 AI Chatbot Guide

## Overview

The EV Energy Assistant is an intelligent chatbot that helps you interact with the vehicle energy prediction system using natural language. Ask questions, get insights, and learn about electric vehicles without navigating through complex menus.

## How to Use

### Starting the Chatbot

**Option 1: Integrated (Recommended)**
```bash
streamlit run app.py
```
Then navigate to the **💬 AI Chatbot** tab

**Option 2: Standalone**
```bash
streamlit run chatbot.py
```

## What You Can Ask

### 🤖 Model Questions

**Performance & Rankings:**
- "What's the best model?"
- "Which model has the highest accuracy?"
- "Show me the top 3 models"
- "What is the worst performing model?"

**Specific Model Info:**
- "Tell me about Random Forest"
- "How does XGBoost perform?"
- "What's the RMSE of LightGBM?"
- "Is Decision Tree overfitting?"

**Comparisons:**
- "Compare Random Forest and XGBoost"
- "Which is better: Gradient Boosting or LightGBM?"
- "Compare all models"

### 🚗 Electric Vehicle Information

**Vehicle Types:**
- "What are the vehicle types?"
- "What's the difference between EV and PHEV?"
- "Tell me about hybrid vehicles"
- "Compare gasoline vs electric"

**Battery & Efficiency:**
- "What is SOC?"
- "Tell me about battery"
- "What affects energy efficiency?"
- "How does temperature affect consumption?"
- "What is regenerative braking?"

**Energy Consumption:**
- "What factors affect energy consumption?"
- "How does speed affect efficiency?"
- "Why do EVs use more energy in cold weather?"

### 🔮 Predictions

**How-To:**
- "How do I make a prediction?"
- "What parameters do I need?"
- "Can I predict energy consumption?"

**Understanding Results:**
- "What does RMSE mean?"
- "How accurate are the predictions?"
- "What is R² score?"

### 📊 Dataset Information

**General Info:**
- "Tell me about the dataset"
- "How much data is loaded?"
- "What is VED?"
- "Where is the data from?"

**Features:**
- "What features are used?"
- "Show me the input variables"
- "What data does the model use?"

**Statistics:**
- "How many vehicles are in the dataset?"
- "How many samples do we have?"
- "What's the date range of the data?"

### ❓ Help & Capabilities

- "Help"
- "What can you do?"
- "Show me your capabilities"

## Quick Action Buttons

The chatbot interface includes quick action buttons for common queries:

- 🏆 **Best Model** - Shows the top performing model
- 🚗 **Vehicle Types** - Explains different vehicle categories
- 📊 **Dataset Info** - Provides dataset statistics
- 🔮 **How to Predict** - Guides you through making predictions
- ⚡ **Efficiency Factors** - Lists what affects energy consumption
- 🔋 **Battery Info** - Explains battery and SOC concepts

## Example Conversations

### Example 1: Learning About Models

**You:** "What's the best model?"

**Assistant:** 
```
🏆 Best Performing Model: Random Forest

Performance Metrics:
- Test RMSE: 0.8995
- Test MAE: 0.5576
- Test R²: 0.8387
- Overfitting Gap: 0.0234

This model achieves 83.9% accuracy in predicting energy consumption!
```

### Example 2: Understanding EVs

**You:** "What's the difference between EV and PHEV?"

**Assistant:**
```
🚗 Vehicle Types in Dataset

3. PHEV (Plug-in Hybrid)
- Can charge battery from external source
- Has both gas engine and electric motor
- Can run on electric-only mode

4. EV (Electric Vehicle)
- Fully electric, zero emissions
- No gas engine
- Must be plugged in to charge
```

### Example 3: Comparing Models

**You:** "Compare Random Forest and XGBoost"

**Assistant:**
```
📊 Model Comparison: Random Forest vs XGBoost

Random Forest:
- RMSE: 0.8995
- R²: 0.8387

XGBoost:
- RMSE: 0.9187
- R²: 0.8317

🏆 Winner: Random Forest (lower RMSE is better)
```

## Tips for Best Results

1. **Be Specific**: Instead of "tell me about models", try "what's the best model?"

2. **Use Keywords**: Include words like "model", "predict", "EV", "battery", "dataset"

3. **Ask Follow-ups**: The chatbot maintains context, so you can ask related questions

4. **Try Quick Actions**: Use the sidebar buttons for instant answers

5. **Natural Language**: You don't need exact phrases - the chatbot understands variations

## Features

### Conversational Memory
The chatbot remembers your conversation within the session, allowing for natural follow-up questions.

### Context-Aware Responses
Responses are tailored based on the loaded models and dataset, showing actual performance metrics.

### Quick Stats Sidebar
See real-time statistics about the best model and dataset size.

### Clear Chat
Reset the conversation anytime with the "Clear Chat" button.

## Technical Details

### Response Categories

The chatbot handles:
- Greetings and help requests
- Model performance queries
- Model comparisons
- Individual model details
- EV and vehicle information
- Battery and efficiency topics
- Dataset statistics
- Feature information
- Prediction guidance

### Integration

The chatbot is fully integrated with:
- `VehicleEnergyPredictor` class
- Trained ML models
- Dataset statistics
- Real-time performance metrics

## Troubleshooting

**Chatbot not responding?**
- Make sure models are loaded (wait for initial loading)
- Check that you're on the correct page/tab
- Try refreshing the browser

**Getting generic responses?**
- Be more specific with your question
- Use keywords related to models, EVs, or predictions
- Try the quick action buttons

**Want to start over?**
- Click the "Clear Chat" button in the sidebar
- Or refresh the page

## Future Enhancements

Planned features:
- Voice input support
- Multi-language support
- Prediction directly from chat
- Export chat history
- Custom model training suggestions
- Real-time data visualization in chat

## Feedback

Have suggestions for the chatbot? Want to add new capabilities? Please contribute or open an issue!

---

**Happy Chatting! 🤖**
