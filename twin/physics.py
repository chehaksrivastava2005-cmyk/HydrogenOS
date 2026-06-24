from twin.constants import *

def calculate_h2_moles(
    current,
    time_seconds
):

    return (
        current * time_seconds
    ) / (2 * FARADAY)


def calculate_h2_volume_cm3(
    moles,
    pressure_bar=DEFAULT_PRESSURE,
    temp_k=DEFAULT_TEMP
):

    pressure_pa = pressure_bar * 100000

    volume_m3 = (
        moles * R * temp_k
    ) / pressure_pa

    return volume_m3 * 1e6


def calculate_power(
    voltage,
    current
):

    return voltage * current


def calculate_efficiency(
    actual_h2,
    theoretical_h2
):

    if theoretical_h2 == 0:
        return 0

    return (
        actual_h2 /
        theoretical_h2
    ) * 100
