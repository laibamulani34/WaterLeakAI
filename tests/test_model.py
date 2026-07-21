import joblib
import pandas as pd


def test_model_loading():

    model = joblib.load(
        "models/water_leak_model.pkl"
    )

    assert model is not None



def test_prediction():

    model = joblib.load(
        "models/water_leak_model.pkl"
    )


    sample = pd.DataFrame({

        "FlowRate_LPM":[100],
        "Pressure_bar":[3],
        "Temperature_C":[25],
        "Rainfall_mm":[0],
        "PipeAge_years":[10],
        "PipeDiameter_mm":[300],
        "Vibration":[0.5],
        "District_Zone_B":[0],
        "District_Zone_C":[1],
        "District_Zone_D":[0],
        "PipeMaterial_PVC":[1],
        "PipeMaterial_Steel":[0]

    })


    sample = sample[model.feature_names_in_]


    result = model.predict(sample)


    assert result[0] in [0,1]