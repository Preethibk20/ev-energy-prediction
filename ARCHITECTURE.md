# 🏗️ System Architecture

## Overview

```
┌─────────────────────────────────────────────────────────────┐
│                     USER INTERFACE                          │
│                    (Streamlit Web App)                      │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                    MAIN APPLICATION                         │
│                        (app.py)                             │
│                                                             │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐    │
│  │  AI Chatbot  │  │    Model     │  │  Prediction  │    │
│  │     Tab      │  │  Comparison  │  │   Interface  │    │
│  └──────────────┘  └──────────────┘  └──────────────┘    │
│                                                             │
│  ┌──────────────┐                                          │
│  │    Model     │                                          │
│  │   Details    │                                          │
│  └──────────────┘                                          │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                  CORE ML ENGINE                             │
│           (energy_prediction_model.py)                      │
│                                                             │
│  ┌──────────────────────────────────────────────────────┐  │
│  │         VehicleEnergyPredictor Class                 │  │
│  │                                                      │  │
│  │  • Data Loading                                     │  │
│  │  • Preprocessing                                    │  │
│  │  • Feature Engineering                              │  │
│  │  • Model Training                                   │  │
│  │  • Evaluation                                       │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                    ML MODELS LAYER                          │
│                                                             │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐  │
│  │  Random  │  │   KNN    │  │ LightGBM │  │ Gradient │  │
│  │  Forest  │  │          │  │          │  │ Boosting │  │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘  │
│                                                             │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐  │
│  │ XGBoost  │  │ Decision │  │  Ridge   │  │  Linear  │  │
│  │          │  │   Tree   │  │          │  │          │  │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘  │
│                                                             │
│  ┌──────────┐                                              │
│  │  Lasso   │                                              │
│  │          │                                              │
│  └──────────┘                                              │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                      DATA LAYER                             │
│                                                             │
│  ┌──────────────────┐         ┌──────────────────┐        │
│  │  Dynamic Data    │         │   Static Data    │        │
│  │  (CSV Files)     │         │  (Excel Files)   │        │
│  │                  │         │                  │        │
│  │ • VED_Part1/     │         │ • ICE & HEV      │        │
│  │ • VED_Part2/     │         │ • PHEV & EV      │        │
│  └──────────────────┘         └──────────────────┘        │
└─────────────────────────────────────────────────────────────┘
```

## Component Details

### 1. User Interface Layer

**Technology:** Streamlit  
**File:** `app.py`, `chatbot.py`

**Components:**
- **AI Chatbot Tab**: Natural language Q&A interface
- **Model Comparison**: Visual comparison of all models
- **Prediction Interface**: Input parameters and get predictions
- **Model Details**: Deep analysis of individual models

**Features:**
- Responsive design
- Real-time updates
- Interactive visualizations
- Session state management

---

### 2. Application Layer

**Main App (`app.py`):**
```python
┌─────────────────────────────────────┐
│         Streamlit App               │
│                                     │
│  • Page routing                     │
│  • Session management               │
│  • Chatbot integration              │
│  • Model caching                    │
│  • User input handling              │
└─────────────────────────────────────┘
```

**Chatbot Module (`chatbot.py`):**
```python
┌─────────────────────────────────────┐
│      EVChatbot Class                │
│                                     │
│  • Message processing               │
│  • Context management               │
│  • Response generation              │
│  • Knowledge base                   │
└─────────────────────────────────────┘
```

---

### 3. ML Engine Layer

**Core Class (`energy_prediction_model.py`):**

```python
class VehicleEnergyPredictor:
    
    ┌─────────────────────────────────┐
    │      Data Pipeline              │
    │                                 │
    │  1. load_data()                 │
    │     ↓                           │
    │  2. preprocess_data()           │
    │     ↓                           │
    │  3. split_data()                │
    │     ↓                           │
    │  4. initialize_models()         │
    │     ↓                           │
    │  5. train_and_evaluate()        │
    │     ↓                           │
    │  6. compare_models()            │
    └─────────────────────────────────┘
```

**Key Methods:**

| Method | Purpose | Output |
|--------|---------|--------|
| `load_data()` | Load CSV and Excel files | Merged DataFrame |
| `preprocess_data()` | Clean and engineer features | X, y arrays |
| `split_data()` | Train/test split + scaling | Scaled datasets |
| `initialize_models()` | Create model instances | Model dictionary |
| `train_and_evaluate()` | Train and test all models | Results dictionary |
| `compare_models()` | Generate comparison report | Comparison DataFrame |

---

### 4. ML Models Layer

**Model Architecture:**

```
Input Features (8 dimensions)
        ↓
   Scaling Layer
   (StandardScaler)
        ↓
    ┌───────────────────────────────┐
    │     Model Selection           │
    │                               │
    │  • Random Forest (100 trees)  │
    │  • KNN (5 neighbors)          │
    │  • LightGBM (100 estimators)  │
    │  • Gradient Boosting          │
    │  • XGBoost                    │
    │  • Decision Tree              │
    │  • Ridge Regression           │
    │  • Linear Regression          │
    │  • Lasso Regression           │
    └───────────────────────────────┘
        ↓
   Prediction Output
   (Energy Consumption)
```

**Model Parameters:**

```python
Random Forest:
  - n_estimators: 100
  - max_depth: 10
  - n_jobs: -1 (parallel)

XGBoost:
  - n_estimators: 100
  - max_depth: 5
  - learning_rate: 0.1

LightGBM:
  - n_estimators: 100
  - max_depth: 5
  - learning_rate: 0.1
```

---

### 5. Data Layer

**Data Flow:**

```
Raw Data Sources
       ↓
┌──────────────────────────────────┐
│   Dynamic Data (CSV)             │
│   • 22 weeks Part 1              │
│   • 32 weeks Part 2              │
│   • ~10,000 samples per week     │
└──────────────────────────────────┘
       ↓
┌──────────────────────────────────┐
│   Static Data (Excel)            │
│   • Vehicle specifications       │
│   • Engine types                 │
│   • Weight, dimensions           │
└──────────────────────────────────┘
       ↓
    Merge on VehId
       ↓
┌──────────────────────────────────┐
│   Preprocessed Dataset           │
│   • Feature engineering          │
│   • Missing value handling       │
│   • Encoding categorical vars    │
└──────────────────────────────────┘
       ↓
   Train/Test Split
       ↓
┌──────────────────────────────────┐
│   Training Set (80%)             │
│   • Model training               │
│   • Feature scaling              │
└──────────────────────────────────┘
       ↓
┌──────────────────────────────────┐
│   Test Set (20%)                 │
│   • Model evaluation             │
│   • Performance metrics          │
└──────────────────────────────────┘
```

---

## Data Flow Diagram

### Prediction Flow

```
User Input
    ↓
┌─────────────────────┐
│  Input Parameters   │
│  • Speed            │
│  • RPM              │
│  • Load             │
│  • Temperature      │
│  • AC/Heater        │
│  • SOC              │
│  • Engine Type      │
└─────────────────────┘
    ↓
┌─────────────────────┐
│  Feature Scaling    │
│  (StandardScaler)   │
└─────────────────────┘
    ↓
┌─────────────────────┐
│  Model Selection    │
│  (User Choice)      │
└─────────────────────┘
    ↓
┌─────────────────────┐
│  Prediction         │
│  (model.predict())  │
└─────────────────────┘
    ↓
┌─────────────────────┐
│  Display Result     │
│  • Energy value     │
│  • Confidence       │
│  • Visualization    │
└─────────────────────┘
```

### Chatbot Flow

```
User Question
    ↓
┌─────────────────────┐
│  Message Processing │
│  • Lowercase        │
│  • Keyword extract  │
└─────────────────────┘
    ↓
┌─────────────────────┐
│  Intent Detection   │
│  • Model query?     │
│  • EV info?         │
│  • Dataset info?    │
│  • Prediction help? │
└─────────────────────┘
    ↓
┌─────────────────────┐
│  Context Retrieval  │
│  • Model results    │
│  • Dataset stats    │
│  • Knowledge base   │
└─────────────────────┘
    ↓
┌─────────────────────┐
│  Response Gen       │
│  • Format answer    │
│  • Add metrics      │
│  • Include visuals  │
└─────────────────────┘
    ↓
Display to User
```

---

## Technology Stack

### Frontend
- **Streamlit** - Web framework
- **Matplotlib** - Static plots
- **Seaborn** - Statistical visualizations

### Backend
- **Python 3.8+** - Core language
- **Pandas** - Data manipulation
- **NumPy** - Numerical computing

### Machine Learning
- **scikit-learn** - ML algorithms & preprocessing
- **XGBoost** - Gradient boosting
- **LightGBM** - Fast gradient boosting

### Data Storage
- **CSV** - Dynamic driving data
- **Excel** - Static vehicle data

---

## Performance Optimizations

### 1. Caching
```python
@st.cache_resource
def load_or_train_models():
    # Models cached after first load
    # Instant subsequent loads
```

### 2. Parallel Processing
```python
RandomForestRegressor(n_jobs=-1)  # Use all CPU cores
KNeighborsRegressor(n_jobs=-1)    # Parallel predictions
```

### 3. Data Sampling
```python
load_data(sample_weeks=4)  # Load subset for speed
# Full dataset: sample_weeks=54
```

### 4. Model Optimization
- Limited tree depth (max_depth=5-10)
- Reduced estimators for speed
- Early stopping in gradient boosting

---

## Security Considerations

### Data Privacy
- No personal information stored
- Vehicle IDs anonymized
- Local processing only

### Input Validation
- Parameter range checking
- Type validation
- SQL injection prevention (N/A - no database)

### Error Handling
- Try-catch blocks
- Graceful degradation
- User-friendly error messages

---

## Scalability

### Current Capacity
- **Data**: Up to 54 weeks (~500K samples)
- **Models**: 9 concurrent models
- **Users**: Single user (local deployment)

### Scaling Options

**Horizontal Scaling:**
- Deploy on cloud (AWS, Azure, GCP)
- Use load balancer
- Multiple instances

**Vertical Scaling:**
- More CPU cores for parallel processing
- More RAM for larger datasets
- GPU for deep learning models

**Database Integration:**
- Replace CSV with PostgreSQL
- Add caching layer (Redis)
- Implement data streaming

---

## Deployment Architecture

### Local Deployment (Current)
```
User's Computer
    ↓
Streamlit Server (localhost:8501)
    ↓
Python Backend
    ↓
Local Data Files
```

### Cloud Deployment (Future)
```
Users (Multiple)
    ↓
Load Balancer
    ↓
Streamlit Instances (Auto-scaled)
    ↓
ML Model Service
    ↓
Database (PostgreSQL)
    ↓
Object Storage (S3)
```

---

## File Structure

```
project/
│
├── app.py                    # Main application
├── chatbot.py                # Standalone chatbot
├── energy_prediction_model.py # ML engine
│
├── data/
│   ├── VED_DynamicData_Part1/
│   ├── VED_DynamicData_Part2/
│   └── VED_Static_Data_*.xlsx
│
├── docs/
│   ├── README.md
│   ├── CHATBOT_GUIDE.md
│   ├── QUICK_START.md
│   └── ARCHITECTURE.md (this file)
│
├── tests/
│   ├── test_chatbot.py
│   └── demo_chatbot.py
│
└── utils/
    ├── run_app.bat
    └── run_chatbot.bat
```

---

## API Reference

### VehicleEnergyPredictor

```python
class VehicleEnergyPredictor:
    """Main ML engine for energy prediction"""
    
    def __init__(self, data_path, static_data_ice, static_data_ev)
    def load_data(self, sample_weeks=4) -> pd.DataFrame
    def preprocess_data(self) -> Tuple[pd.DataFrame, pd.Series]
    def split_data(self, test_size=0.2, random_state=42)
    def initialize_models(self)
    def train_and_evaluate(self)
    def compare_models(self) -> pd.DataFrame
    def visualize_results(self, save_path='model_comparison.png')
    def save_results(self, filename='model_results.csv')
    def run_full_pipeline(self, sample_weeks=4) -> pd.DataFrame
```

### EVChatbot

```python
class EVChatbot:
    """Chatbot for Q&A about models and EVs"""
    
    def __init__(self, predictor: VehicleEnergyPredictor)
    def get_model_info(self, model_name=None) -> str
    def make_prediction(self, params: list) -> str
    def get_ev_info(self, topic: str) -> str
    def process_message(self, message: str) -> str
```

---

## Monitoring & Logging

### Current Implementation
- Console output for training progress
- Streamlit status messages
- Error display in UI

### Future Enhancements
- Structured logging (logging module)
- Performance metrics tracking
- User interaction analytics
- Model drift detection

---

**For more details, see:**
- README.md - General documentation
- CHATBOT_GUIDE.md - Chatbot usage
- QUICK_START.md - Getting started
