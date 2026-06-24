import pandas as pd

from twin.simulator import Simulator

sim = Simulator()

rows = []

for current in [x/100 for x in range(80,421)]:

    voltage = 1.23 + 12*(current/64)

    state = sim.run(
        current=current,
        voltage=voltage
    )

    rows.append({

        "current": current,

        "hydrogen": state.hydrogen_rate,

        "health": state.health_score,

        "power": state.power
    })

df = pd.DataFrame(rows)

pareto = []

for i,row in df.iterrows():

    dominated = False

    for j,other in df.iterrows():

        if i == j:
            continue

        better_h2 = other["hydrogen"] >= row["hydrogen"]

        better_health = other["health"] >= row["health"]

        lower_power = other["power"] <= row["power"]

        strictly_better = (
            (
                other["hydrogen"] > row["hydrogen"]
            )
            or
            (
                other["health"] > row["health"]
            )
            or
            (
                other["power"] < row["power"]
            )
        )

        if (
            better_h2
            and
            better_health
            and
            lower_power
            and
            strictly_better
        ):
            dominated = True
            break

    if not dominated:
        pareto.append(row)

pareto_df = pd.DataFrame(pareto)

print()

print("="*50)
print("PARETO FRONT")
print("="*50)

print()

print(
    pareto_df[
        [
            "current",
            "hydrogen",
            "health",
            "power"
        ]
    ]
)

print()

pareto_df.to_csv(
    "data/pareto_front.csv",
    index=False
)
