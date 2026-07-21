# Data Card

## Dataset Summary
Describe the source, schema, and intended use of the dataset here.

## Data Collection
Document how the data was collected and any known limitations.

## Sensitivity and Privacy
Note whether the data contains sensitive or personally identifiable information.
# Dataset Card: Water Leak Sensor Dataset

## Dataset Overview

This dataset is created for the Water Leak Anomaly Intelligence System.

The dataset represents sensor readings collected from water distribution pipelines to identify abnormal conditions that may indicate possible leakage.

Because real municipal leak datasets are difficult to access due to infrastructure privacy and operational restrictions, a realistic synthetic dataset was generated.

---

# Dataset Purpose

The purpose of this dataset is to train and evaluate Machine Learning models that can identify pipeline conditions requiring field inspection.

Decision supported:

"Which sensor patterns should trigger maintenance inspection?"

---

# Data Source

## Type

Synthetic Dataset

## Generation Method

The dataset was generated using Python with realistic assumptions based on water pipeline behaviour.

The generator creates:

- Normal pipeline conditions
- Leak-like abnormal conditions
- Sensor noise
- Different pipe characteristics

---

# License and Usage

Dataset License:

Synthetic data created for educational and research purposes.

No private or protected information is included.

---

# Dataset Features

| Feature | Description |
|---|---|
| FlowRate_LPM | Water flow rate in litres per minute |
| Pressure_bar | Pipeline pressure measurement |
| Temperature_C | Environmental temperature |
| Rainfall_mm | Rainfall measurement |
| PipeAge_years | Age of pipeline |
| PipeDiameter_mm | Diameter of pipe |
| Vibration | Pipeline vibration level |
| District | Pipeline location zone |
| PipeMaterial | Material type of pipeline |
| LeakLabel | Target variable |

---

# Target Variable

## LeakLabel

Binary classification target:

| Value | Meaning |
|---|---|
| 0 | Normal pipeline condition |
| 1 | Possible leak detected |

---

# Data Quality

Data preprocessing performed:

- Missing value checking
- Duplicate checking
- Data type validation
- Outlier inspection
- Feature encoding

---

# Limitations

This dataset has some limitations:

- It is not collected from real water infrastructure.
- Artificial patterns may not represent all real leak scenarios.
- Model performance may decrease on unseen real-world systems.
- Real deployment requires validation with field sensor data.

---

# Ethical Considerations

The dataset does not contain:

- Personal information
- Private infrastructure details
- Sensitive user data

The model should support engineers and maintenance teams, not replace human inspection decisions.

---

# Future Dataset Improvements

Future improvements include:

- Integration with real IoT pipeline sensors.
- Inclusion of historical maintenance records.
- Real geographic pipeline information.
- Long-term time-series monitoring data.