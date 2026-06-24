import pandas as pd
import numpy as np

df = pd.read_csv(
    "data/experimental_data.csv"
)

voltages = df["voltage"].values
currents = df["current"].values

def current_from_voltage(voltage):

    return float(
        np.interp(
            voltage,
            voltages,
            currents
        )
    )