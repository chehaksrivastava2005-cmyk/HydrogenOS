from twin.state import ElectrolyzerState

from twin.physics import (
    calculate_h2_moles,
    calculate_h2_volume_cm3,
    calculate_power
)

from twin.health import (
    internal_resistance,
    membrane_health,
    degradation_score
)


class Simulator:

    def run(
        self,
        current,
        voltage,
        temperature=299,
        pressure=1.4,
        runtime=60
    ):

        moles = calculate_h2_moles(
            current,
            runtime
        )

        h2_volume = calculate_h2_volume_cm3(
            moles,
            pressure,
            temperature
        )

        power = calculate_power(
            voltage,
            current
        )

        resistance = internal_resistance(
            voltage,
            current
        )

        health = membrane_health(
            resistance,
            current
        )

        degradation = degradation_score(
            health
        )

        efficiency = max(
            0,
            min(
                100,
                (1.23 / voltage) * 100
            )
        )

        return ElectrolyzerState(

            current=current,

            voltage=voltage,

            temperature=temperature,

            pressure=pressure,

            power=power,

            hydrogen_rate=h2_volume,

            efficiency=efficiency,

            internal_resistance=resistance,

            degradation_score=degradation,

            health_score=health
        )
