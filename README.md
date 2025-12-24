# AI-Driven Smart Manufacturing Optimization (Simulation-Based)

## Overview
This project demonstrates an AI-driven smart manufacturing optimization system using
simulation-based IoT data, deep learning, autonomous navigation logic, and NLP-assisted
system monitoring.

The goal of the project is to showcase how AI techniques can be applied to optimize
manufacturing workflows, predict defects, support autonomous navigation, and analyze
system logs in an intelligent factory environment.

---

## System Architecture
- **IoT Data Simulation** → Synthetic sensor data generation
- **Deep Learning (LSTM)** → Defect prediction from time-series data
- **Autonomous Navigation** → Obstacle-aware path planning (BFS)
- **NLP Log Analysis** → Intelligent system monitoring

---

## Modules

### 1. IoT Sensor Data Simulation
- Generates synthetic machine sensor data including:
  - Temperature
  - Vibration
  - Throughput
  - Defect rate
- Acts as a realistic data source for downstream AI models.

📁 `data/generate_iot_data.py`

---

### 2. LSTM-Based Workflow Optimization
- Uses a Deep RNN (LSTM) model built with TensorFlow.
- Learns temporal patterns from IoT sensor streams.
- Predicts defect probability to enable proactive optimization.

📁 `models/lstm_workflow_optimizer.py`

---

### 3. Autonomous Navigation & Obstacle Avoidance
- Simulates autonomous movement inside a factory grid.
- Uses BFS-based path planning to avoid obstacles.
- Guarantees deterministic and optimal routing when a path exists.

📁 `navigation/autonomous_route_planner.py`

---

### 4. NLP-Based System Log Analysis
- Processes unstructured system logs using TF-IDF.
- Converts textual logs into numerical features.
- Enables intelligent monitoring and decision support.

📁 `nlp/log_analyzer.py`

---

## Technologies Used
- Python
- TensorFlow / Keras
- Scikit-learn
- Pandas, NumPy
- NLP (TF-IDF)
- Algorithmic Path Planning (BFS)

---

## How to Run

```bash
# Activate virtual environment
venv\Scripts\activate

# Generate IoT data
python data\generate_iot_data.py

# Train LSTM model
python models\lstm_workflow_optimizer.py

# Run autonomous navigation simulation
python navigation\autonomous_route_planner.py

# Run NLP log analysis
python nlp\log_analyzer.py
