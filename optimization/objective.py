from twin.simulator import Simulator

sim = Simulator()

def objective_score(
    current
):

    voltage = 1.23 + 12*(current/64)

    state = sim.run(
        current=current,
        voltage=voltage
    )

    score = (

        state.hydrogen_rate

        +

        0.5 * state.health_score

        -

        0.2 * state.power

    )

    return score
