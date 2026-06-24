from twin.simulator import Simulator

sim = Simulator()

def analyze_system():

    state = sim.run(
        current=2.21,
        voltage=2.45
    )

    return {

        "current":
            state.current,

        "voltage":
            state.voltage,

        "power":
            state.power,

        "hydrogen":
            state.hydrogen_rate,

        "health":
            state.health_score,

        "efficiency":
            state.efficiency,

        "temperature":
            state.temperature,

        "pressure":
            state.pressure
    }