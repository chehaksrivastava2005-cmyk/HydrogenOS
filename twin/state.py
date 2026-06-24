from dataclasses import dataclass

@dataclass
class ElectrolyzerState:

    current: float
    voltage: float
    temperature: float
    pressure: float

    power: float

    hydrogen_rate: float

    efficiency: float

    internal_resistance: float

    degradation_score: float

    health_score: float

