import pandas as pd
import numpy as np

from twin.simulator import Simulator
from twin.polarization import cell_voltage

sim = Simulator()

rows = []

for _ in range(10000):

    current = np.random.uniform(
        0.8,
        4.2
    )

    voltage = cell_voltage(current)

    state = sim.run(
        current=current,
        voltage=voltage
    )

    rows.append({

        'current': current,

        'voltage': voltage,

        'power': state.power,

        'hydrogen_rate': state.hydrogen_rate,

        'efficiency': state.efficiency,

        'health_score': state.health_score
    })

df = pd.DataFrame(rows)

df.to_csv(
    'data/synthetic_experiments.csv',
    index=False
)

print()
print('='*50)
print(f'Generated {len(df)} experiments')
print('='*50)
print()
print(df.head())
print()

