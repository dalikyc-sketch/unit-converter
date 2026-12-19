"""Скорость (участник 3). Базовая единица - метр в секунду."""
from converter.common import convert_by_factor

SPEED_UNITS = {
    "m/s": 1.0,
    "km/h": 1000 / 3600,
    "mph": 1609.344 / 3600,
    "knot": 1852 / 3600,
}


def convert_speed(value, from_unit, to_unit):
    if value < 0:
        raise ValueError("Скорость не может быть отрицательной")
    return convert_by_factor(value, from_unit, to_unit, SPEED_UNITS)
