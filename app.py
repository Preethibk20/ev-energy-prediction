"""
Interactive Web Interface for Vehicle Energy Consumption Prediction
Switch between models and get real-time predictions
"""

import streamlit as st
import pandas as pd
import numpy as np
import pickle
import os
from energy_prediction_model import VehicleEnergyPredictor
import matplotlib.pyplot as plt
import seaborn as sns

# Page config
st.set_page_config(
    page_title="Vehicle Energy Predictor",
    page_icon="🚗",
    layout="wide"
)

# Custom CSS
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 0.5rem 0;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if 'predictor' not in st.session_state:
    st.session_state.predictor = None
    st.session_state.trained = False

@st.cache_resource
def load_or_train_models():
    """Load pre-trained models or train new ones (cached)"""
    import os
    import pickle
    
    # Check if pre-trained models exist
    if os.path.exists('trained_models.pkl'):
        try:
            print("Loading pre-trained models from trained_models.pkl...")
            with open('trained_models.pkl', 'rb') as f:
                models_package = pickle.load(f)
            
            # Create predictor object and populate it
            predictor = VehicleEnergyPredictor()
            predictor.scaler = models_package['scaler']
            predictor.X = pd.DataFrame(columns=models_package['feature_names'])
            
            # Reconstruct results dictionary
            predictor.results = {}
            for name, model in models_package['models'].items():
                predictor.results[name] = {
                    'model': model,
                    'test_rmse': models_package['metadata'][name]['test_rmse'],
                    'test_mae': models_package['metadata'][name]['test_mae'],
                    'test_r2': models_package['metadata'][name]['test_r2'],
                    'train_rmse': models_package['metadata'][name]['train_rmse'],
                    'train_r2': models_package['metadata'][name]['train_r2'],
                    'predictions': None
                }
            
            print(f"✅ Loaded {len(predictor.results)} pre-trained models")
            return predictor
            
        except Exception as e:
            print(f"⚠️ Error loading pre-trained models: {e}")
            print("Falling back to training new models...")
    
    # Train new models if no pre-trained file exists
    print("Training new models (this takes ~30 seconds)...")
    predictor = VehicleEnergyPredictor()
    predictor.load_data(sample_weeks=4)
    predictor.preprocess_data()
    predictor.split_data()
    predictor.initialize_models()
    predictor.train_and_evaluate()
    return predictor

# Header
st.markdown('<h1 class="main-header">🚗 Vehicle Energy Consumption Predictor</h1>', unsafe_allow_html=True)
st.markdown("---")

# Sidebar
with st.sidebar:
    st.header("⚙️ Configuration")
    
    # Info about models
    st.info("Models are cached and load automatically")
    
    st.markdown("---")
    st.markdown("### 📊 Navigation")
    page = st.radio(
        "Select Page:",
        ["💬 AI Chatbot", "Model Comparison", "Make Predictions", "Model Details"]
    )

# Load models (cached)
with st.spinner('🔄 Loading models... This takes ~30 seconds on first run'):
    predictor = load_or_train_models()

# Initialize chatbot
if 'chatbot_messages' not in st.session_state:
    st.session_state.chatbot_messages = []

def process_chatbot_message(message, predictor):
    """Process chatbot messages"""
    message_lower = message.lower()
    
    # Greetings
    if any(word in message_lower for word in ['hello', 'hi', 'hey', 'start']):
        return """
Hello! 👋 I'm your **EV Energy Assistant**. I can help you with:

🤖 **Model Information** - Ask about ML models and their performance  
🔮 **Predictions** - Make energy consumption predictions  
🚗 **EV Knowledge** - Learn about electric and hybrid vehicles  
📊 **Data Insights** - Get insights from the VED dataset

**Try asking:**
- "What's the best model?"
- "Tell me about electric vehicles"
- "How do I make a prediction?"
- "Compare Random Forest and XGBoost"
"""
    
    # Model queries
    if 'best model' in message_lower or 'top model' in message_lower:
        best = min(predictor.results.items(), key=lambda x: x[1]['test_rmse'])
        return f"""
🏆 **Best Performing Model: {best[0]}**

**Performance Metrics:**
- Test RMSE: {best[1]['test_rmse']:.4f}
- Test MAE: {best[1]['test_mae']:.4f}
- Test R²: {best[1]['test_r2']:.4f}
- Overfitting Gap: {(best[1]['train_r2'] - best[1]['test_r2']):.4f}

This model achieves {best[1]['test_r2']*100:.1f}% accuracy in predicting energy consumption!
"""
    
    if 'compare' in message_lower and 'model' in message_lower:
        # Extract model names
        models_mentioned = [m for m in predictor.results.keys() if m.lower() in message_lower]
        if len(models_mentioned) >= 2:
            m1, m2 = models_mentioned[0], models_mentioned[1]
            r1, r2 = predictor.results[m1], predictor.results[m2]
            winner = m1 if r1['test_rmse'] < r2['test_rmse'] else m2
            return f"""
📊 **Model Comparison: {m1} vs {m2}**

**{m1}:**
- RMSE: {r1['test_rmse']:.4f}
- R²: {r1['test_r2']:.4f}

**{m2}:**
- RMSE: {r2['test_rmse']:.4f}
- R²: {r2['test_r2']:.4f}

🏆 **Winner:** {winner} (lower RMSE is better)
"""
        else:
            top3 = sorted(predictor.results.items(), key=lambda x: x[1]['test_rmse'])[:3]
            return "**Top 3 Models:**\n\n" + "\n\n".join([
                f"**{i+1}. {name}**\n- RMSE: {r['test_rmse']:.4f}\n- R²: {r['test_r2']:.4f}"
                for i, (name, r) in enumerate(top3)
            ])
    
    # Individual model info
    for model_name in predictor.results.keys():
        if model_name.lower() in message_lower:
            result = predictor.results[model_name]
            rank = sorted(predictor.results.items(), key=lambda x: x[1]['test_rmse']).index((model_name, result)) + 1
            return f"""
📈 **{model_name} Details**

**Performance Ranking:** #{rank} out of {len(predictor.results)} models

**Test Metrics:**
- RMSE: {result['test_rmse']:.4f}
- MAE: {result['test_mae']:.4f}
- R² Score: {result['test_r2']:.4f}

**Training Metrics:**
- Train RMSE: {result['train_rmse']:.4f}
- Train R²: {result['train_r2']:.4f}

**Overfitting Analysis:**
- Gap: {(result['train_r2'] - result['test_r2']):.4f}
- Status: {'✅ Low' if (result['train_r2'] - result['test_r2']) < 0.05 else '⚠️ Moderate' if (result['train_r2'] - result['test_r2']) < 0.1 else '❌ High'}
"""
    
    # EV information - EXPANDED
    if any(word in message_lower for word in ['ev', 'electric', 'vehicle type', 'phev', 'hev', 'car', 'automobile']):
        if 'type' in message_lower or 'difference' in message_lower or 'compare' in message_lower:
            return """
🚗 **Vehicle Types in Dataset**

**1. Gasoline (ICE)**
- Traditional internal combustion engine
- Uses only gasoline fuel
- 264 vehicles in dataset

**2. HEV (Hybrid Electric Vehicle)**
- Combines gas engine + electric motor
- Cannot plug in to charge
- Battery charged through regenerative braking
- 92 vehicles in dataset

**3. PHEV (Plug-in Hybrid)**
- Can charge battery from external source
- Has both gas engine and electric motor
- Can run on electric-only mode
- 27 vehicles in dataset (combined with EV)

**4. EV (Electric Vehicle)**
- Fully electric, zero emissions
- No gas engine
- Must be plugged in to charge
- 27 vehicles in dataset (combined with PHEV)
"""
        elif 'battery' in message_lower or 'soc' in message_lower:
            return """
🔋 **Battery & SOC Information**

**SOC (State of Charge):**
- Represents battery level as percentage (0-100%)
- Higher SOC = more available energy
- Critical for EVs and PHEVs

**Factors Affecting Battery:**
- Temperature (cold reduces efficiency)
- Driving style (aggressive = faster drain)
- Climate control usage (AC/heater)
- Vehicle speed and acceleration

**Regenerative Braking:**
- Converts kinetic energy back to electricity
- Recharges battery during deceleration
- Improves overall efficiency
"""
        elif 'efficiency' in message_lower or 'consumption' in message_lower:
            return """
⚡ **Energy Efficiency Factors**

**Key Factors Affecting Consumption:**

1. **Driving Behavior**
   - Speed (higher = more energy)
   - Acceleration patterns
   - Braking frequency

2. **Environmental**
   - Outside temperature
   - Road conditions
   - Terrain (hills vs flat)

3. **Vehicle Load**
   - Engine RPM
   - Absolute load percentage
   - Mass air flow

4. **Climate Control**
   - AC power consumption
   - Heater usage
   - Cabin temperature

5. **Battery State**
   - SOC level
   - Battery health
   - Charging patterns
"""
        elif 'charge' in message_lower or 'charging' in message_lower:
            return """
🔌 **EV Charging Information**

**Charging Levels:**

**Level 1 (120V - Home Outlet)**
- Speed: 3-5 miles of range per hour
- Time: 20-40 hours for full charge
- Best for: Overnight charging, PHEVs

**Level 2 (240V - Home/Public)**
- Speed: 12-80 miles of range per hour
- Time: 4-10 hours for full charge
- Best for: Home charging, workplace, public stations

**DC Fast Charging (Level 3)**
- Speed: 100-200+ miles in 20-30 minutes
- Time: 30-60 minutes for 80% charge
- Best for: Road trips, quick top-ups

**Charging Tips:**
- Charge to 80% for daily use (extends battery life)
- Avoid frequent 100% charges
- Use DC fast charging sparingly
- Charge overnight when electricity is cheaper
"""
        elif 'range' in message_lower or 'distance' in message_lower or 'miles' in message_lower or 'how far' in message_lower:
            return """
📏 **EV Range Information**

**Typical EV Ranges (2024):**
- Budget EVs: 150-250 miles
- Mid-range EVs: 250-350 miles
- Premium EVs: 350-500+ miles

**Factors Affecting Range:**

**Reduces Range:**
- Cold weather (20-40% reduction)
- High speeds (highway driving)
- Heavy AC/heating use
- Aggressive acceleration
- Hilly terrain
- Headwinds

**Increases Range:**
- Moderate speeds (45-65 mph optimal)
- Mild weather (60-80°F)
- Smooth driving
- Regenerative braking
- Flat terrain

**Range Anxiety Solutions:**
- Plan routes with charging stations
- Use apps like PlugShare, ChargePoint
- Keep battery above 20%
- Pre-condition cabin while plugged in
"""
        elif 'cost' in message_lower or 'price' in message_lower or 'expensive' in message_lower or 'cheap' in message_lower or 'save' in message_lower:
            return """
💰 **EV Cost Information**

**Purchase Costs (2024):**
- Budget EVs: $25,000-$35,000
- Mid-range EVs: $35,000-$55,000
- Premium EVs: $55,000-$100,000+
- Luxury EVs: $100,000+

**Federal Tax Credit:**
- Up to $7,500 for new EVs
- Up to $4,000 for used EVs
- Income and price restrictions apply

**Operating Costs:**

**Electricity vs Gasoline:**
- EV: ~$0.04-$0.06 per mile
- Gas: ~$0.12-$0.15 per mile
- **Savings: 60-70% on fuel**

**Maintenance:**
- EVs: 40% lower maintenance costs
- No oil changes
- No transmission service
- Fewer brake replacements (regen braking)
- No spark plugs, belts, exhaust

**Total Cost of Ownership:**
- EVs often cheaper over 5-10 years
- Despite higher upfront cost
- Savings from fuel + maintenance
"""
        elif 'environment' in message_lower or 'emission' in message_lower or 'green' in message_lower or 'climate' in message_lower or 'pollution' in message_lower:
            return """
🌍 **Environmental Impact of EVs**

**Emissions:**
- **Zero tailpipe emissions**
- Overall emissions depend on electricity source
- Coal power: ~200g CO2/mile
- Natural gas: ~100g CO2/mile
- Renewable energy: ~0g CO2/mile
- US average: ~100g CO2/mile (vs 400g for gas cars)

**Lifecycle Analysis:**
- Battery production has environmental cost
- EVs break even after 15,000-30,000 miles
- Over lifetime: 50-70% less emissions than gas cars

**Benefits:**
- Reduced air pollution in cities
- Lower noise pollution
- No oil spills or leaks
- Supports renewable energy grid

**Battery Recycling:**
- 90%+ of battery materials recyclable
- Second-life use in energy storage
- Improving recycling technology
"""
        elif 'advantage' in message_lower or 'benefit' in message_lower or 'pro' in message_lower or 'why ev' in message_lower:
            return """
✅ **Advantages of Electric Vehicles**

**Financial:**
- Lower fuel costs (60-70% savings)
- Reduced maintenance (40% savings)
- Federal and state tax incentives
- HOV lane access in some states
- Lower insurance in some cases

**Performance:**
- Instant torque (quick acceleration)
- Smooth, quiet ride
- Lower center of gravity (better handling)
- Consistent power delivery

**Environmental:**
- Zero tailpipe emissions
- Reduced carbon footprint
- Less noise pollution
- Supports clean energy

**Convenience:**
- Charge at home overnight
- No gas station visits
- Pre-condition cabin remotely
- Over-the-air software updates

**Technology:**
- Advanced driver assistance
- Large touchscreens
- Smart connectivity
- Regular feature updates
"""
        elif 'disadvantage' in message_lower or 'drawback' in message_lower or 'con' in message_lower or 'problem' in message_lower or 'issue' in message_lower:
            return """
⚠️ **Challenges of Electric Vehicles**

**Range & Charging:**
- Limited range vs gas cars
- Longer refueling time
- Charging infrastructure still growing
- Range anxiety for long trips

**Cost:**
- Higher upfront purchase price
- Battery replacement expensive (rare)
- Limited used EV market

**Practical:**
- Cold weather reduces range
- Apartment/condo charging challenges
- Towing reduces range significantly
- Fewer service centers

**Battery:**
- Degradation over time (gradual)
- Replacement cost ($5,000-$15,000)
- Environmental impact of production

**Solutions:**
- Charging network expanding rapidly
- Prices dropping with scale
- Battery technology improving
- More models available
"""
        elif 'popular' in message_lower or 'recommend' in message_lower or 'which ev' in message_lower or 'best ev' in message_lower:
            return """
🏆 **Popular Electric Vehicles (2024)**

**Budget-Friendly:**
- Nissan Leaf: $28,000-$36,000
- Chevrolet Bolt EV/EUV: $27,000-$32,000
- Hyundai Kona Electric: $33,000-$40,000

**Mid-Range:**
- Tesla Model 3: $40,000-$55,000
- Ford Mustang Mach-E: $40,000-$60,000
- Volkswagen ID.4: $38,000-$48,000
- Hyundai Ioniq 5: $41,000-$56,000
- Kia EV6: $42,000-$58,000

**Premium:**
- Tesla Model Y: $47,000-$67,000
- BMW iX: $85,000-$110,000
- Mercedes EQS: $105,000-$150,000
- Audi e-tron: $70,000-$90,000

**Luxury:**
- Tesla Model S: $75,000-$105,000
- Porsche Taycan: $85,000-$185,000
- Lucid Air: $70,000-$170,000

**Trucks/SUVs:**
- Ford F-150 Lightning: $50,000-$90,000
- Rivian R1T/R1S: $70,000-$90,000
- GMC Hummer EV: $80,000-$110,000
"""
        elif 'future' in message_lower or 'trend' in message_lower or '2030' in message_lower or '2035' in message_lower or 'coming' in message_lower:
            return """
🔮 **Future of Electric Vehicles**

**Market Trends:**
- 50%+ of new car sales will be EVs by 2030
- Many countries banning gas car sales by 2035
- 100+ EV models available by 2025
- Prices approaching gas car parity

**Technology Advances:**

**Batteries:**
- Solid-state batteries (2025-2030)
- 500+ mile ranges becoming standard
- 10-minute fast charging
- Lower costs ($50-70/kWh by 2030)

**Charging:**
- 350kW+ ultra-fast chargers
- Wireless charging
- Battery swap stations
- Vehicle-to-grid (V2G) technology

**Features:**
- Autonomous driving
- Advanced AI assistants
- Augmented reality displays
- Improved efficiency

**Infrastructure:**
- Millions of public chargers
- Charging at every parking spot
- Solar-powered charging stations
- Smart grid integration

**Predictions:**
- EVs cheaper than gas cars by 2027
- 90%+ of new sales EVs by 2040
- Used EV market will mature
- Battery recycling industry grows
"""
    
    # Dataset queries
    if 'dataset' in message_lower or 'data' in message_lower or 'ved' in message_lower:
        return f"""
📊 **Vehicle Energy Dataset (VED) Information**

**Current Session:**
- Samples loaded: {len(predictor.X):,}
- Features used: {len(predictor.X.columns)}
- Training samples: {len(predictor.X_train):,}
- Test samples: {len(predictor.X_test):,}

**Full Dataset:**
- Total distance: ~374,000 miles
- Total vehicles: 383 personal cars
  - 264 Gasoline vehicles
  - 92 HEVs
  - 27 PHEV/EVs
- Location: Ann Arbor, Michigan, USA
- Duration: November 2017 - November 2018

**Citation:**
Geunseob (GS) Oh, David J. LeBlanc, Huei Peng
"Vehicle Energy Dataset (VED), A Large-scale Dataset for Vehicle Energy Consumption Research"
IEEE T-ITS, 2020
"""
    
    # Features
    if 'feature' in message_lower:
        features = list(predictor.X.columns)
        return "**Model Features:**\n\n" + "\n".join([f"- {f}" for f in features])
    
    # Prediction help
    if 'predict' in message_lower or 'prediction' in message_lower:
        return """
🔮 **Making Predictions**

To predict energy consumption:

1. **Go to "Make Predictions" page** (use sidebar navigation)

2. **Choose input method:**
   - **Manual Input**: Adjust sliders for vehicle parameters
   - **Sample Data**: Test on real VED data

3. **Select a model** (Random Forest recommended)

4. **Click "Predict"** to get results

**Key Parameters:**
- Vehicle Speed (km/h)
- Engine RPM
- Load percentage
- Temperature
- AC/Heater power
- Battery SOC
- Engine type
"""
    
    # Help
    if 'help' in message_lower or 'what can you' in message_lower or 'capabilities' in message_lower:
        return """
🤖 **What I Can Help With**

**Model Questions:**
- "What's the best model?"
- "Tell me about Random Forest"
- "Compare XGBoost and LightGBM"
- "Show me model rankings"

**Predictions:**
- "How do I make a prediction?"
- "What parameters are needed?"

**EV Information:**
- "What are the vehicle types?"
- "Explain battery SOC"
- "What affects energy efficiency?"
- "Compare EV vs PHEV"
- "Tell me about EV charging"
- "What's the range of EVs?"
- "How much do EVs cost?"
- "What are the advantages of EVs?"
- "Show me popular EVs"
- "What's the future of EVs?"

**Dataset Info:**
- "Tell me about the dataset"
- "What features are used?"
- "How much data is loaded?"

Just ask me anything!
"""
    
    # Default response
    return """
I'm not quite sure what you're asking. Here are some things you can try:

💡 **Suggestions:**
- "What's the best model?"
- "Tell me about electric vehicles"
- "How do I make a prediction?"
- "Compare models"
- "Show me dataset info"

Type **"help"** to see all my capabilities!
"""

# PAGE 0: AI Chatbot
if page == "💬 AI Chatbot":
    st.header("🤖 AI Assistant - Ask Me Anything!")
    
    col1, col2 = st.columns([2, 1])
    
    with col2:
        st.markdown("### ⚡ Quick Questions")
        if st.button("🏆 Best Model", use_container_width=True):
            st.session_state.chatbot_messages.append({
                'role': 'user',
                'content': 'What is the best model?'
            })
            st.rerun()
        
        if st.button("🚗 Vehicle Types", use_container_width=True):
            st.session_state.chatbot_messages.append({
                'role': 'user',
                'content': 'Tell me about vehicle types'
            })
            st.rerun()
        
        if st.button("📊 Dataset Info", use_container_width=True):
            st.session_state.chatbot_messages.append({
                'role': 'user',
                'content': 'Tell me about the dataset'
            })
            st.rerun()
        
        if st.button("🔮 How to Predict", use_container_width=True):
            st.session_state.chatbot_messages.append({
                'role': 'user',
                'content': 'How do I make a prediction?'
            })
            st.rerun()
        
        if st.button("⚡ Efficiency Factors", use_container_width=True):
            st.session_state.chatbot_messages.append({
                'role': 'user',
                'content': 'What affects energy efficiency?'
            })
            st.rerun()
        
        if st.button("🔋 Battery Info", use_container_width=True):
            st.session_state.chatbot_messages.append({
                'role': 'user',
                'content': 'Tell me about battery and SOC'
            })
            st.rerun()
        
        if st.button("🔌 EV Charging", use_container_width=True):
            st.session_state.chatbot_messages.append({
                'role': 'user',
                'content': 'Tell me about EV charging'
            })
            st.rerun()
        
        if st.button("📏 EV Range", use_container_width=True):
            st.session_state.chatbot_messages.append({
                'role': 'user',
                'content': 'Tell me about EV range'
            })
            st.rerun()
        
        if st.button("💰 EV Costs", use_container_width=True):
            st.session_state.chatbot_messages.append({
                'role': 'user',
                'content': 'Tell me about EV costs'
            })
            st.rerun()
        
        if st.button("🌍 Environment", use_container_width=True):
            st.session_state.chatbot_messages.append({
                'role': 'user',
                'content': 'Tell me about environmental impact'
            })
            st.rerun()
        
        if st.button("✅ EV Advantages", use_container_width=True):
            st.session_state.chatbot_messages.append({
                'role': 'user',
                'content': 'What are the advantages of EVs?'
            })
            st.rerun()
        
        if st.button("🏆 Popular EVs", use_container_width=True):
            st.session_state.chatbot_messages.append({
                'role': 'user',
                'content': 'What are popular electric vehicles?'
            })
            st.rerun()
        
        if st.button("🔮 EV Future", use_container_width=True):
            st.session_state.chatbot_messages.append({
                'role': 'user',
                'content': 'Tell me about the future of EVs'
            })
            st.rerun()
        
        st.markdown("---")
        
        if st.button("🗑️ Clear Chat", use_container_width=True):
            st.session_state.chatbot_messages = []
            st.rerun()
        
        st.markdown("---")
        st.markdown("### 📈 Quick Stats")
        best = min(predictor.results.items(), key=lambda x: x[1]['test_rmse'])
        st.metric("Best Model", best[0])
        st.metric("Accuracy", f"{best[1]['test_r2']*100:.1f}%")
        st.metric("Samples", f"{len(predictor.X):,}")
    
    with col1:
        # Chat container
        chat_container = st.container()
        
        # Display chat history
        with chat_container:
            if len(st.session_state.chatbot_messages) == 0:
                st.info("👋 **Welcome!** Ask me anything about the ML models, electric vehicles, or the dataset. Try the Quick Questions on the right to get started!")
            
            for message in st.session_state.chatbot_messages:
                if message['role'] == 'user':
                    with st.chat_message("user"):
                        st.write(message['content'])
                else:
                    with st.chat_message("assistant", avatar="🤖"):
                        st.markdown(message['content'])
        
        # Chat input
        user_input = st.chat_input("Ask me anything about EV energy prediction...")
        
        if user_input:
            # Add user message
            st.session_state.chatbot_messages.append({
                'role': 'user',
                'content': user_input
            })
            
            # Get bot response
            response = process_chatbot_message(user_input, predictor)
            
            # Add bot response
            st.session_state.chatbot_messages.append({
                'role': 'assistant',
                'content': response
            })
            
            st.rerun()

# PAGE 1: Model Comparison
if page == "Model Comparison":
    st.header("📊 Model Performance Comparison")
    
    # Create comparison dataframe
    comparison_data = []
    for name, result in predictor.results.items():
        comparison_data.append({
            'Model': name,
            'Test RMSE': result['test_rmse'],
            'Test MAE': result['test_mae'],
            'Test R²': result['test_r2'],
            'Train RMSE': result['train_rmse'],
            'Train R²': result['train_r2']
        })
    
    df_comparison = pd.DataFrame(comparison_data).sort_values('Test RMSE')
    
    # Display metrics for best model
    best_model = df_comparison.iloc[0]
    
    st.markdown(f"### 🏆 Best Model: **{best_model['Model']}**")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Test RMSE", f"{best_model['Test RMSE']:.4f}")
    with col2:
        st.metric("Test MAE", f"{best_model['Test MAE']:.4f}")
    with col3:
        st.metric("Test R²", f"{best_model['Test R²']:.4f}")
    
    st.markdown("---")
    
    # Display full comparison table
    st.subheader("📋 All Models Performance")
    st.dataframe(
        df_comparison.style.background_gradient(subset=['Test R²'], cmap='Greens')
                          .background_gradient(subset=['Test RMSE', 'Test MAE'], cmap='Reds_r')
                          .format({
                              'Test RMSE': '{:.4f}',
                              'Test MAE': '{:.4f}',
                              'Test R²': '{:.4f}',
                              'Train RMSE': '{:.4f}',
                              'Train R²': '{:.4f}'
                          }),
        use_container_width=True
    )
    
    # Visualizations
    st.markdown("---")
    st.subheader("📈 Visual Comparison")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # RMSE comparison
        fig1, ax1 = plt.subplots(figsize=(10, 6))
        models = df_comparison['Model'].tolist()
        rmse_values = df_comparison['Test RMSE'].tolist()
        colors = ['#2ecc71' if i == 0 else '#3498db' for i in range(len(models))]
        ax1.barh(models, rmse_values, color=colors)
        ax1.set_xlabel('RMSE (Lower is Better)', fontsize=12)
        ax1.set_title('Model Comparison - RMSE', fontsize=14, fontweight='bold')
        ax1.invert_yaxis()
        plt.tight_layout()
        st.pyplot(fig1)
    
    with col2:
        # R² comparison
        fig2, ax2 = plt.subplots(figsize=(10, 6))
        r2_values = df_comparison['Test R²'].tolist()
        colors = ['#2ecc71' if i == 0 else '#e74c3c' for i in range(len(models))]
        ax2.barh(models, r2_values, color=colors)
        ax2.set_xlabel('R² Score (Higher is Better)', fontsize=12)
        ax2.set_title('Model Comparison - R² Score', fontsize=14, fontweight='bold')
        ax2.invert_yaxis()
        plt.tight_layout()
        st.pyplot(fig2)

# PAGE 2: Make Predictions
elif page == "Make Predictions":
    st.header("🎯 Make Predictions")
    
    # Model selector
    model_names = list(predictor.results.keys())
    selected_model = st.selectbox(
        "Select Model:",
        model_names,
        index=model_names.index('Random Forest') if 'Random Forest' in model_names else 0
    )
    
    st.markdown("---")
    
    # Input method
    input_method = st.radio("Input Method:", ["Manual Input", "Use Sample Data"])
    
    if input_method == "Manual Input":
        st.subheader("Enter Vehicle Parameters")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            speed = st.slider("Vehicle Speed (km/h)", 0, 150, 60)
            maf = st.slider("Mass Air Flow (g/sec)", 0.0, 50.0, 10.0, 0.1)
            rpm = st.slider("Engine RPM", 0, 6000, 2000, 100)
        
        with col2:
            load = st.slider("Absolute Load (%)", 0, 100, 50)
            temp = st.slider("Outside Temperature (°C)", -20, 40, 20)
            ac_power = st.slider("AC Power (kW)", 0.0, 5.0, 0.0, 0.1)
        
        with col3:
            heater = st.slider("Heater Power (Watts)", 0, 3000, 0, 100)
            soc = st.slider("Battery SOC (%)", 0, 100, 50)
            engine_type = st.selectbox("Engine Type", ['Gasoline', 'HEV', 'PHEV', 'EV'])
        
        # Create input dataframe
        engine_type_map = {'Gasoline': 0, 'HEV': 1, 'PHEV': 2, 'EV': 3}
        
        input_data = pd.DataFrame({
            'Vehicle Speed[km/h]': [speed],
            'MAF[g/sec]': [maf],
            'Engine RPM[RPM]': [rpm],
            'Absolute Load[%]': [load],
            'Air Conditioning Power[kW]': [ac_power],
            'Heater Power[Watts]': [heater],
            'HV Battery SOC[%]': [soc],
            'EngineType_Encoded': [engine_type_map[engine_type]]
        })
        
    else:
        st.subheader("Sample Test Data")
        sample_size = st.slider("Number of samples", 1, 100, 10)
        sample_indices = np.random.choice(len(predictor.X_test), size=sample_size, replace=False)
        input_data = predictor.X_test.iloc[sample_indices]
        st.dataframe(input_data.head(10), use_container_width=True)
    
    # Predict button
    if st.button("🚀 Predict Energy Consumption", type="primary"):
        model = predictor.results[selected_model]['model']
        
        # Scale input
        input_scaled = predictor.scaler.transform(input_data)
        
        # Make prediction
        predictions = model.predict(input_scaled)
        
        st.markdown("---")
        st.subheader("📊 Prediction Results")
        
        if len(predictions) == 1:
            # Single prediction
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Model Used", selected_model)
            with col2:
                st.metric("Predicted Energy", f"{predictions[0]:.4f} L/hr")
            with col3:
                test_rmse = predictor.results[selected_model]['test_rmse']
                st.metric("Model RMSE", f"{test_rmse:.4f}")
        else:
            # Multiple predictions
            results_df = input_data.copy()
            results_df['Predicted_Energy'] = predictions
            
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Samples", len(predictions))
            with col2:
                st.metric("Mean Prediction", f"{predictions.mean():.4f} L/hr")
            with col3:
                st.metric("Std Dev", f"{predictions.std():.4f}")
            
            st.dataframe(results_df, use_container_width=True)
            
            # Plot predictions
            fig, ax = plt.subplots(figsize=(10, 4))
            ax.plot(predictions, marker='o', linestyle='-', linewidth=2, markersize=6)
            ax.set_xlabel('Sample Index')
            ax.set_ylabel('Predicted Energy (L/hr)')
            ax.set_title(f'Predictions using {selected_model}')
            ax.grid(True, alpha=0.3)
            st.pyplot(fig)

# PAGE 3: Model Details
elif page == "Model Details":
    st.header("🔍 Model Details")
    
    # Model selector
    selected_model = st.selectbox(
        "Select Model to Inspect:",
        list(predictor.results.keys())
    )
    
    result = predictor.results[selected_model]
    
    # Display detailed metrics
    st.subheader(f"📈 {selected_model} Performance")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Train RMSE", f"{result['train_rmse']:.4f}")
        st.metric("Test RMSE", f"{result['test_rmse']:.4f}")
    
    with col2:
        st.metric("Train MAE", f"{result['train_mae']:.4f}")
        st.metric("Test MAE", f"{result['test_mae']:.4f}")
    
    with col3:
        st.metric("Train R²", f"{result['train_r2']:.4f}")
        st.metric("Test R²", f"{result['test_r2']:.4f}")
    
    with col4:
        overfitting = result['train_r2'] - result['test_r2']
        st.metric("Overfitting Gap", f"{overfitting:.4f}")
        if overfitting < 0.05:
            st.success("✅ Low overfitting")
        elif overfitting < 0.1:
            st.warning("⚠️ Moderate overfitting")
        else:
            st.error("❌ High overfitting")
    
    st.markdown("---")
    
    # Actual vs Predicted plot
    st.subheader("📊 Actual vs Predicted")
    
    fig, ax = plt.subplots(figsize=(10, 6))
    predictions = result['predictions']
    actual = predictor.y_test
    
    # Scatter plot
    ax.scatter(actual, predictions, alpha=0.5, s=20, edgecolors='k', linewidth=0.5)
    
    # Perfect prediction line
    min_val = min(actual.min(), predictions.min())
    max_val = max(actual.max(), predictions.max())
    ax.plot([min_val, max_val], [min_val, max_val], 'r--', lw=2, label='Perfect Prediction')
    
    ax.set_xlabel('Actual Energy Consumption', fontsize=12)
    ax.set_ylabel('Predicted Energy Consumption', fontsize=12)
    ax.set_title(f'{selected_model} - Actual vs Predicted', fontsize=14, fontweight='bold')
    ax.legend()
    ax.grid(True, alpha=0.3)
    
    st.pyplot(fig)
    
    # Residuals plot
    st.subheader("📉 Residuals Analysis")
    
    residuals = actual - predictions
    
    col1, col2 = st.columns(2)
    
    with col1:
        fig1, ax1 = plt.subplots(figsize=(8, 5))
        ax1.scatter(predictions, residuals, alpha=0.5, s=20)
        ax1.axhline(y=0, color='r', linestyle='--', lw=2)
        ax1.set_xlabel('Predicted Values')
        ax1.set_ylabel('Residuals')
        ax1.set_title('Residual Plot')
        ax1.grid(True, alpha=0.3)
        st.pyplot(fig1)
    
    with col2:
        fig2, ax2 = plt.subplots(figsize=(8, 5))
        ax2.hist(residuals, bins=50, edgecolor='black', alpha=0.7)
        ax2.set_xlabel('Residuals')
        ax2.set_ylabel('Frequency')
        ax2.set_title('Residuals Distribution')
        ax2.axvline(x=0, color='r', linestyle='--', lw=2)
        ax2.grid(True, alpha=0.3)
        st.pyplot(fig2)

# Footer
st.markdown("---")
st.markdown("""
    <div style='text-align: center; color: #666;'>
        <p>Vehicle Energy Dataset (VED) - ML Prediction Interface</p>
        <p>Built with Streamlit | 10 ML Models Available</p>
    </div>
""", unsafe_allow_html=True)
