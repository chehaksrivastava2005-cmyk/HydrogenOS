import math

def cell_voltage(
    current,
    area=64
):

    current_density = current / area

    E_rev = 1.23

    activation_loss = (
        0.08 *
        math.log(
            current_density + 1
        )
    )

    ohmic_loss = (
        12 *
        current_density
    )

    return (
        E_rev +
        activation_loss +
        ohmic_loss
    )
