from optimization.optimizer import study
from twin.simulator import Simulator

sim = Simulator()

def optimize_system():

    current = study.best_params["current"]

    voltage = 1.23 + 12*(current/64)

    state = sim.run(
        current=current,
        voltage=voltage
    )

    return {

        "best_current":
        current,

        "best_score":
        study.best_value,

        "hydrogen":
        state.hydrogen_rate,

        "health":
        state.health_score,

        "power":
        state.power,

        "efficiency":
        state.efficiency
    }
