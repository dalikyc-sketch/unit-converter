"""Масса (участник 1). Базовая единица - килограмм."""
from converter.common import convert_by_factor

MASS_UNITS = {
    "mg": 0.000001,
    "g": 0.001,
    "kg": 1.0,
    "t": 1000.0,
    "lb": 0.45359237,
    "oz": 0.028349523125,
}


def convert_mass(value, from_unit, to_unit):
    if value < 0:
        raise ValueError("Масса не может быть отрицательной")
    return convert_by_factor(value, from_unit, to_unit, MASS_UNITS)
