def internal_resistance(
    voltage,
    current
):

    E_rev = 1.23

    if current <= 0:
        return 0

    return (
        voltage - E_rev
    ) / current


def membrane_health(
    resistance,
    current
):

    health = 100 - (
        resistance * 20
        +
        current * 10
    )

    return max(
        0,
        min(
            100,
            health
        )
    )


def degradation_score(
    health
):

    return 100 - health
