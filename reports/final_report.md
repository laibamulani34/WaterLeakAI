# Water Leak Anomaly Intelligence System

## Engineering Report

### MindForgeAI Internship 2026

---

# 1. Executive Summary

Water distribution networks are critical infrastructure systems that require continuous monitoring to prevent water loss and maintenance failures.

Pipeline leaks are difficult to detect at an early stage because sensor measurements such as flow rate and pressure contain noise and abnormal patterns may vary depending on pipeline conditions.

This project develops an AI-based Water Leak Anomaly Intelligence System that analyzes pipeline sensor data and predicts whether a condition requires field inspection.

The system uses Machine Learning classification techniques to identify leak-related patterns from sensor features.

Multiple models were evaluated, including Dummy Classifier, Decision Tree, Random Forest, and Gradient Boosting.

Among all tested models, Random Forest achieved the best performance with an accuracy of 99.96% and was selected as the final model.

A Streamlit-based application was developed to demonstrate real-time prediction capability. The system helps maintenance teams prioritize inspection activities and supports faster decision-making.

The model is designed as a decision-support tool and does not replace professional engineering inspection.

---

# 2. Problem Framing

## Stakeholder

The main stakeholders are:

- Municipal water authorities
- Pipeline maintenance teams
- Infrastructure engineers
- Field inspection workers

---

## Operational Decision

The system supports the decision:

"Which pipeline conditions should trigger field inspection?"

Instead of manually checking all pipelines, the model identifies suspicious sensor patterns and helps prioritize inspection resources.

---

## Unit of Analysis

One row in the dataset represents:

A single pipeline sensor observation recorded at a specific time.

Each observation contains:

- Sensor measurements
- Pipeline characteristics
- Environmental information
- Leak status label

---

## Machine Learning Task

The problem is formulated as a:

Binary Classification Problem

Target variable:

LeakLabel

Classes:

0 → Normal condition

1 → Leak suspected

---

## Prediction Objective

The model predicts whether current pipeline conditions indicate a possible leak requiring inspection.

---

## Harm Analysis

### False Negative

A real leak is missed.

Possible consequences:

- Water wastage
- Infrastructure damage
- Increased repair cost

### False Positive

A normal pipeline is marked suspicious.

Possible consequences:

- Unnecessary inspection cost
- Additional workload

Because missing leaks can create higher damage, recall is considered an important metric.

---

## Success Criteria

The model should:

- Detect leak patterns accurately.
- Maintain high recall.
- Provide reliable inspection recommendations.
# 3. Dataset Acquisition and Data Governance

## Dataset Source

Real-world water pipeline leak datasets are difficult to access because municipal infrastructure data is usually private and sensitive.

Therefore, a realistic synthetic dataset was generated for this project.

The synthetic dataset represents water pipeline sensor observations including:

- Flow measurements
- Pressure readings
- Environmental conditions
- Pipeline characteristics
- Leak status information

The dataset was generated using Python with predefined realistic patterns to simulate normal and abnormal pipeline behaviour.

---

## Dataset Generation Approach

The dataset generator creates two main conditions:

### Normal Pipeline Condition

Normal conditions represent stable pipeline operation with:

- Expected flow range
- Stable pressure
- Low vibration levels
- Normal environmental conditions

### Leak Condition

Leak scenarios are represented using abnormal patterns such as:

- Pressure reduction
- Unexpected flow variation
- Increased vibration
- Sensor noise

Random variation was added to simulate realistic sensor uncertainty.

---

## Data Governance

The dataset does not contain:

- Personal information
- Private customer information
- Sensitive infrastructure identifiers

Only technical sensor-related features are used.

The dataset is intended for educational and research purposes.

---

# 4. Dataset Features

The dataset contains the following variables:

| Feature | Description |
|---|---|
| FlowRate_LPM | Water flow measurement |
| Pressure_bar | Pipeline pressure value |
| Temperature_C | Temperature condition |
| Rainfall_mm | Rainfall measurement |
| PipeAge_years | Age of pipeline |
| PipeDiameter_mm | Pipeline diameter |
| Vibration | Pipeline vibration level |
| District | Pipeline zone information |
| PipeMaterial | Pipeline material category |
| LeakLabel | Target variable |

---

# 5. Exploratory Data Analysis

Exploratory Data Analysis (EDA) was performed before model training to understand data quality, feature behaviour and possible leakage issues.

The following analysis was performed:

- Dataset shape inspection
- Data type checking
- Missing value analysis
- Duplicate checking
- Statistical summary
- Feature distribution analysis
- Target class distribution
- Correlation analysis
- Outlier inspection

---

## EDA Findings

### Finding 1: Dataset Quality

The dataset contained complete sensor records with no critical missing values.

Impact on modelling:

No aggressive missing-value handling was required.

---

### Finding 2: Target Distribution

The target variable contained both normal and leak conditions.

Impact on modelling:

Class distribution was checked before model training to ensure the model learns both classes.

---

### Finding 3: Sensor Variation

Flow and pressure values showed different behaviour between normal and leak conditions.

Impact on modelling:

These features were retained because they provide important leak-related information.

---

### Finding 4: Categorical Features

Pipeline properties such as district zone and pipe material contained categorical information.

Impact on modelling:

Categorical encoding was applied before model training.

---

### Finding 5: Possible Data Leakage Check

Features were reviewed to ensure that only information available at prediction time was used.

Impact on modelling:

Future information was removed to maintain realistic prediction behaviour.