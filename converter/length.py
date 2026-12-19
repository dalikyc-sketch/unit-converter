"""Длина (участник 1). Базовая единица - метр."""
from converter.common import convert_by_factor

LENGTH_UNITS = {
    "mm": 0.001,
    "cm": 0.01,
    "m": 1.0,
    "km": 1000.0,
    "in": 0.0254,
    "ft": 0.3048,
    "mi": 1609.344,
}


def convert_length(value, from_unit, to_unit):
    if value < 0:
        raise ValueError("Длина не может быть отрицательной")
    return convert_by_factor(value, from_unit, to_unit, LENGTH_UNITS)
