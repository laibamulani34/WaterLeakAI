# Model Card

## Model Summary
Describe the model architecture, training objective, and intended use here.

## Training Details
Include training data, evaluation metrics, and known limitations.

## Ethical Considerations
Document any fairness, safety, or deployment concerns.
# Model Card: Water Leak Anomaly Intelligence System

## Model Overview

This model is developed to identify abnormal water pipeline conditions that may require field inspection.

The model uses sensor-based pipeline information and predicts whether a possible leak condition exists.

---

# Model Type

Machine Learning Task:

Classification

Model Used:

Random Forest Classifier

---

# Model Objective

The objective of this model is to support water maintenance teams by identifying pipeline patterns that may indicate leakage.

The model provides an early warning signal and helps prioritize field inspections.

---

# Target Variable

Target:

LeakLabel

Classes:

| Class | Meaning |
|---|---|
| 0 | Normal condition |
| 1 | Leak suspected |

---

# Input Features

The model uses the following features:

- Flow Rate
- Pressure
- Temperature
- Rainfall
- Pipe Age
- Pipe Diameter
- Vibration
- District information
- Pipe Material

---

# Model Training

## Dataset

Synthetic water sensor dataset.

## Data Split

Training Data:

80%

Testing Data:

20%

## Validation Strategy

The dataset was divided using stratified train-test splitting to maintain class distribution.

---

# Models Compared

The following models were evaluated:

1. Dummy Classifier
2. Decision Tree
3. Random Forest
4. Gradient Boosting

Random Forest achieved the best performance.

---

# Performance Results

| Metric | Score |
|---|---|
| Accuracy | 99.96% |
| Precision | 99.95% |
| Recall | 99.85% |
| F1 Score | 99.90% |

---

# Model Selection Reason

Random Forest was selected because:

- It provided the highest F1-score.
- It achieved strong recall.
- It reduces overfitting compared with a single decision tree.
- It can capture complex relationships between sensor variables.

---

# Error Consideration

False Negative:

A missed leak can result in:

- Water loss
- Infrastructure damage
- Higher repair costs

Therefore, recall is considered an important evaluation metric.

False Positive:

A false alarm may increase unnecessary inspections.

A balance between recall and precision is required.

---

# Intended Use

The model can be used for:

- Prioritizing pipeline inspection.
- Supporting maintenance decisions.
- Monitoring abnormal sensor patterns.

---

# Limitations

The model should not:

- Replace professional engineering inspection.
- Automatically decide repair actions.
- Be used without validation on real pipeline data.

Limitations:

- Dataset is synthetic.
- Real-world sensor noise may differ.
- Performance may change with different pipeline systems.

---

# Responsible Use

The prediction should be treated as an assistance tool.

Final inspection decisions should involve qualified engineers and field verification.

---

# Future Improvements

Possible improvements:

- Real IoT sensor integration.
- Real-time anomaly detection.
- Leak location prediction.
- GIS visualization.
- Continuous model monitoring.