<<<<<<< HEAD
# WaterLeakAI

WaterLeakAI is a machine learning project focused on detecting and predicting water leak events from sensor or operational data.

## Project Structure

- app/: application code and entry points
- data/: raw and processed datasets
- models/: trained model artifacts
- notebooks/: exploratory notebooks
- reports/: evaluation and analysis reports
- src/: reusable source modules
- tests/: test suite

## Getting Started

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Place your data in the data/raw directory.
3. Start developing in src/ or notebooks/.

# 💧 Water Leak Anomaly Intelligence System

## Project Overview

Water distribution networks face problems such as pipeline leakage, water loss, delayed detection, and unnecessary maintenance costs.

This project develops an AI-based Water Leak Anomaly Detection System that analyzes pipeline sensor data and identifies abnormal conditions that may require field inspection.

The system uses Machine Learning classification models to predict whether a pipeline condition indicates a possible leak.

---

# Problem Statement

Municipal water systems use flow and pressure sensors to monitor pipelines. However:

- Sensor readings are noisy.
- Manual inspection is expensive and time-consuming.
- Small leaks may remain undetected for long periods.
- Maintenance teams need early warning signals.

### Decision:

Which sensor patterns should trigger field inspection?

---

# Objective

The objective of this project is to build a Machine Learning system that:

- Detects abnormal pipeline conditions.
- Predicts possible leaks.
- Supports maintenance teams in prioritizing inspections.
- Reduces water loss and operational costs.

---

# Machine Learning Approach

## ML Task

Classification

## Target Variable

`LeakLabel`

- 0 → Normal condition
- 1 → Leak detected

## Models Compared

The following models were evaluated:

1. Dummy Classifier (Baseline)
2. Decision Tree Classifier
3. Random Forest Classifier
4. Gradient Boosting Classifier

---

# Dataset

A realistic synthetic water sensor dataset was generated because confirmed leak labels are limited in real-world systems.

The dataset contains:

- Flow rate
- Pressure
- Temperature
- Rainfall
- Pipe age
- Pipe diameter
- Vibration
- District information
- Pipe material
- Leak label

---

# Project Structure
WaterLeakAI/

│
├── app/
│ └── app.py

├── data/
│ ├── raw/
│ ├── processed/

├── models/
│ └── water_leak_model.pkl

├── notebooks/
│ ├── 01_EDA.ipynb
│ └── 02_Modeling.ipynb

├── reports/

├── requirements.txt

└── README.md

---

# Model Performance

| Model | Accuracy | F1 Score |
|---|---|---|
| Dummy Classifier | 79.96% | 0 |
| Decision Tree | 99.91% | 99.78% |
| Random Forest | 99.96% | 99.90% |
| Gradient Boosting | 99.94% | 99.86% |

---

# Final Model

## Random Forest Classifier

The Random Forest model was selected because it achieved the best performance.

Performance:

- Accuracy: 99.96%
- Precision: 99.95%
- Recall: 99.85%
- F1 Score: 99.90%

Recall was considered important because missing a real leak can result in water loss and infrastructure damage.

---

# Deployment

A Streamlit web application was developed.

The application allows users to:

- Enter pipeline sensor readings.
- Receive leak prediction.
- Decide whether field inspection is required.

Run application:

```bash
streamlit run app/app.py

Technologies Used
Python
Pandas
NumPy
Scikit-learn
Matplotlib
Seaborn
Streamlit
Jupyter Notebook

Jupyter Notebook
Limitations
Dataset is synthetic and may not represent all real-world pipeline conditions.
Real deployment requires validation with actual sensor data.
Sensor calibration and environmental factors may affect performance.
Future Improvements
Use real municipal sensor datasets.
Add real-time IoT sensor integration.
Develop GIS-based leak location visualization.
Add predictive maintenance recommendations.
=======
# WaterLeakAI
>>>>>>> 0650d02aa24058f23d3292c98f7cdb23b5fc80ac
