import pandas as pd
import numpy as np
import os

# Reproducibility
np.random.seed(42)

# -----------------------------
# Dataset Configuration
# -----------------------------

number_of_pipelines = 500
readings_per_pipeline = 200

total_rows = number_of_pipelines * readings_per_pipeline


# -----------------------------
# Generate Basic Information
# -----------------------------

pipeline_ids = []

for i in range(number_of_pipelines):
    pipeline_ids.extend(
        [f"P{i+1:04d}"] * readings_per_pipeline
    )


# Time-series timestamps

timestamps = pd.date_range(
    start="2025-01-01",
    periods=total_rows,
    freq="h"
)


# -----------------------------
# Pipeline Properties
# -----------------------------

pipe_age = np.random.randint(
    1, 50, total_rows
)

pipe_diameter = np.random.choice(
    [100, 150, 200, 300, 500],
    total_rows
)

pipe_material = np.random.choice(
    ["PVC", "Steel", "Cast Iron"],
    total_rows
)

district = np.random.choice(
    ["Zone_A", "Zone_B", "Zone_C", "Zone_D"],
    total_rows
)


# -----------------------------
# Sensor Data Generation
# -----------------------------

# Normal flow pattern

flow_rate = np.random.normal(
    120,
    20,
    total_rows
)


# Normal pressure

pressure = np.random.normal(
    5,
    0.5,
    total_rows
)


temperature = np.random.normal(
    25,
    5,
    total_rows
)


rainfall = np.random.exponential(
    5,
    total_rows
)


vibration = np.random.normal(
    0.2,
    0.05,
    total_rows
)


# -----------------------------
# Create Leak Conditions
# -----------------------------

leak_probability = (
    (pipe_age > 25) * 0.25 +
    (pressure < 4.5) * 0.25 +
    (vibration > 0.25) * 0.25
)


leak_probability = np.clip(
    leak_probability,
    0,
    0.8
)


leak_label = (
    np.random.random(total_rows)
    < leak_probability
).astype(int)


# Modify sensor values during leaks

pressure[leak_label == 1] -= np.random.uniform(
    1,
    2,
    sum(leak_label)
)

flow_rate[leak_label == 1] += np.random.uniform(
    30,
    80,
    sum(leak_label)
)

vibration[leak_label == 1] += np.random.uniform(
    0.2,
    0.5,
    sum(leak_label)
)


# -----------------------------
# Create DataFrame
# -----------------------------

data = pd.DataFrame({

    "Timestamp": timestamps,

    "Pipeline_ID": pipeline_ids,

    "District": district,

    "FlowRate_LPM": flow_rate,

    "Pressure_bar": pressure,

    "Temperature_C": temperature,

    "Rainfall_mm": rainfall,

    "PipeAge_years": pipe_age,

    "PipeDiameter_mm": pipe_diameter,

    "PipeMaterial": pipe_material,

    "Vibration": vibration,

    "LeakLabel": leak_label

})


# -----------------------------
# Save Dataset
# -----------------------------

save_path = "data/raw/water_sensor_data.csv"

os.makedirs(
    "data/raw",
    exist_ok=True
)

data.to_csv(
    save_path,
    index=False
)


print("Dataset Generated Successfully!")
print("Rows:", len(data))
print(data.head())