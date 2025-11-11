"""
AI Chatbot for Vehicle Energy Prediction
Interactive conversational interface for ML model and EV insights
"""

import streamlit as st
import pandas as pd
import numpy as np
from energy_prediction_model import VehicleEnergyPredictor
import re

class EVChatbot:
    def __init__(self, predictor):
        self.predictor = predictor
        self.context = {
            'last_prediction': None,
            'selected_model': 'Random Forest',
            'conversation_history': []
        }
        
    def get_model_info(self, model_name=None):
        """Get information about models"""
        if model_name:
            if model_name in self.predictor.results:
                result = self.predictor.results[model_name]
                return f"""
**{model_name} Performance:**
- Test RMSE: {result['test_rmse']:.4f}
- Test MAE: {result['test_mae']:.4f}
- Test R²: {result['test_r2']:.4f}
- Overfitting: {(result['train_r2'] - result['test_r2']):.4f}
"""
            else:
                return f"Model '{model_name}' not found. Available models: {', '.join(self.predictor.results.keys())}"
        else:
            # Return best model
            best = min(self.predictor.results.items(), key=lambda x: x[1]['test_rmse'])
            return f"The best performing model is **{best[0]}** with RMSE of {best[1]['test_rmse']:.4f}"
    
    def make_prediction(self, params):
        """Make energy prediction"""
        try:
            model = self.predictor.results[self.context['selected_model']]['model']
            input_scaled = self.predictor.scaler.transform([params])
            prediction = model.predict(input_scaled)[0]
            self.context['last_prediction'] = prediction
            return f"Predicted energy consumption: **{prediction:.4f} L/hr** using {self.context['selected_model']}"
        except Exception as e:
            return f"Error making prediction: {str(e)}"
    
    def get_ev_info(self, topic):
        """Provide EV information"""
        ev_knowledge = {
            'types': """
**Vehicle Types in Dataset:**
- **Gasoline**: Traditional internal combustion engine vehicles
- **HEV (Hybrid)**: Combines gas engine with electric motor, cannot plug in
- **PHEV (Plug-in Hybrid)**: Can charge battery from external source, has both gas and electric
- **EV (Electric)**: Fully electric, no gas engine
""",
            'efficiency': """
**Energy Efficiency Factors:**
- Vehicle speed and acceleration patterns
- Outside temperature (affects battery and AC/heating)
- Battery State of Charge (SOC)
- Engine load and RPM
- Use of climate control (AC/heater)
- Vehicle weight and aerodynamics
""",
            'battery': """
**Battery Information:**
- SOC (State of Charge): Battery level percentage
- Higher SOC generally means better performance
- Temperature affects battery efficiency
- Regenerative braking can recharge battery
""",
            'comparison': """
**Vehicle Type Comparison:**
- **EVs**: Zero emissions, lowest operating cost, limited range
- **PHEVs**: Best of both worlds, can run on electric or gas
- **HEVs**: Better fuel economy than gas, no charging needed
- **Gasoline**: Longest range, most refueling stations
"""
        }
        
        for key, info in ev_knowledge.items():
            if key in topic.lower():
                return info
        
        return "I can tell you about: vehicle types, efficiency factors, battery info, or vehicle comparison."
    
    def process_message(self, message):
        """Process user message and generate response"""
        message_lower = message.lower()
        
        # Greetings
        if any(word in message_lower for word in ['hello', 'hi', 'hey']):
            return """
Hello! 👋 I'm your EV Energy Assistant. I can help you with:

🤖 **Model Information**: Ask about ML models and their performance
🔮 **Predictions**: Make energy consumption predictions
🚗 **EV Knowledge**: Learn about electric and hybrid vehicles
📊 **Data Insights**: Get insights from the VED dataset

What would you like to know?
"""
        
        # Model queries
        if 'best model' in message_lower or 'which model' in message_lower:
            return self.get_model_info()
        
        if 'model' in message_lower:
            # Extract model name
            for model_name in self.predictor.results.keys():
                if model_name.lower() in message_lower:
                    return self.get_model_info(model_name)
            return "Available models: " + ", ".join(self.predictor.results.keys())
        
        # Prediction queries
        if 'predict' in message_lower or 'prediction' in message_lower:
            return """
To make a prediction, I need vehicle parameters. You can:
1. Use the **Prediction** tab to input parameters with sliders
2. Tell me specific values like: "predict for speed 60, rpm 2000"

What parameters would you like to use?
"""
        
        # EV information
        if any(word in message_lower for word in ['ev', 'electric', 'hybrid', 'phev', 'hev']):
            if 'type' in message_lower or 'difference' in message_lower:
                return self.get_ev_info('types')
            elif 'battery' in message_lower:
                return self.get_ev_info('battery')
            elif 'efficiency' in message_lower or 'factor' in message_lower:
                return self.get_ev_info('efficiency')
            elif 'compare' in message_lower or 'comparison' in message_lower:
                return self.get_ev_info('comparison')
            else:
                return self.get_ev_info('general')
        
        # Dataset queries
        if 'dataset' in message_lower or 'data' in message_lower:
            return f"""
**Vehicle Energy Dataset (VED) Information:**
- Total samples loaded: {len(self.predictor.X):,}
- Features: {len(self.predictor.X.columns)}
- Target: Energy consumption (L/hr)
- Vehicles: 383 personal cars (264 Gas, 92 HEV, 27 PHEV/EV)
- Location: Ann Arbor, Michigan
- Duration: Nov 2017 - Nov 2018
"""
        
        # Features
        if 'feature' in message_lower:
            features = list(self.predictor.X.columns)
            return f"**Model Features:**\n" + "\n".join([f"- {f}" for f in features])
        
        # Help
        if 'help' in message_lower or 'what can you' in message_lower:
            return """
**I can help you with:**

📊 **Model Questions:**
- "What's the best model?"
- "Tell me about Random Forest"
- "Compare models"

🔮 **Predictions:**
- "Make a prediction"
- "Predict energy consumption"

🚗 **EV Information:**
- "What are the vehicle types?"
- "Explain battery SOC"
- "Compare EV vs PHEV"

📈 **Dataset Info:**
- "Tell me about the dataset"
- "What features are used?"

Just ask me anything!
"""
        
        # Default response
        return """
I'm not sure I understand. I can help with:
- Model performance and comparisons
- Energy predictions
- EV and hybrid vehicle information
- Dataset insights

Try asking "help" to see what I can do!
"""


def main():
    st.set_page_config(
        page_title="EV Energy Chatbot",
        page_icon="🤖",
        layout="wide"
    )
    
    # Custom CSS
    st.markdown("""
        <style>
        .chat-message {
            padding: 1rem;
            border-radius: 0.5rem;
            margin-bottom: 1rem;
            display: flex;
            flex-direction: column;
        }
        .user-message {
            background-color: #e3f2fd;
            margin-left: 20%;
        }
        .bot-message {
            background-color: #f5f5f5;
            margin-right: 20%;
        }
        .message-header {
            font-weight: bold;
            margin-bottom: 0.5rem;
        }
        </style>
    """, unsafe_allow_html=True)
    
    # Header
    st.title("🤖 EV Energy Assistant")
    st.markdown("Ask me anything about vehicle energy prediction, ML models, or electric vehicles!")
    
    # Initialize
    if 'chatbot' not in st.session_state:
        with st.spinner('🔄 Loading models... This may take a moment...'):
            predictor = VehicleEnergyPredictor()
            predictor.load_data(sample_weeks=4)
            predictor.preprocess_data()
            predictor.split_data()
            predictor.initialize_models()
            predictor.train_and_evaluate()
            st.session_state.chatbot = EVChatbot(predictor)
            st.session_state.messages = []
    
    # Sidebar with quick actions
    with st.sidebar:
        st.header("⚡ Quick Actions")
        
        if st.button("🏆 Best Model"):
            st.session_state.messages.append({
                'role': 'user',
                'content': 'What is the best model?'
            })
        
        if st.button("🚗 Vehicle Types"):
            st.session_state.messages.append({
                'role': 'user',
                'content': 'Tell me about vehicle types'
            })
        
        if st.button("📊 Dataset Info"):
            st.session_state.messages.append({
                'role': 'user',
                'content': 'Tell me about the dataset'
            })
        
        if st.button("🔮 Make Prediction"):
            st.session_state.messages.append({
                'role': 'user',
                'content': 'How do I make a prediction?'
            })
        
        st.markdown("---")
        
        if st.button("🗑️ Clear Chat"):
            st.session_state.messages = []
            st.rerun()
        
        st.markdown("---")
        st.markdown("### 📈 Model Stats")
        best = min(st.session_state.chatbot.predictor.results.items(), 
                  key=lambda x: x[1]['test_rmse'])
        st.metric("Best Model", best[0])
        st.metric("RMSE", f"{best[1]['test_rmse']:.4f}")
        st.metric("R² Score", f"{best[1]['test_r2']:.4f}")
    
    # Chat container
    chat_container = st.container()
    
    # Display chat history
    with chat_container:
        for message in st.session_state.messages:
            if message['role'] == 'user':
                st.markdown(f"""
                    <div class="chat-message user-message">
                        <div class="message-header">👤 You</div>
                        <div>{message['content']}</div>
                    </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                    <div class="chat-message bot-message">
                        <div class="message-header">🤖 Assistant</div>
                    </div>
                """, unsafe_allow_html=True)
                st.markdown(message['content'])
    
    # Chat input
    user_input = st.chat_input("Ask me anything about EV energy prediction...")
    
    if user_input:
        # Add user message
        st.session_state.messages.append({
            'role': 'user',
            'content': user_input
        })
        
        # Get bot response
        response = st.session_state.chatbot.process_message(user_input)
        
        # Add bot response
        st.session_state.messages.append({
            'role': 'assistant',
            'content': response
        })
        
        st.rerun()
    
    # Welcome message
    if len(st.session_state.messages) == 0:
        st.info("👋 Welcome! Ask me anything or use the Quick Actions in the sidebar to get started.")


if __name__ == "__main__":
    main()
