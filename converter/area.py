"""Площадь (участник 3). Базовая единица - квадратный метр."""
from converter.common import convert_by_factor

AREA_UNITS = {
    "cm2": 0.0001,
    "m2": 1.0,
    "a": 100.0,        # сотка (ар)
    "ha": 10000.0,     # гектар
    "km2": 1000000.0,
}


def convert_area(value, from_unit, to_unit):
    if value < 0:
        raise ValueError("Площадь не может быть отрицательной")
    return convert_by_factor(value, from_unit, to_unit, AREA_UNITS)
