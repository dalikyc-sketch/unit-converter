"""Время (участник 2). Базовая единица - секунда."""
from converter.common import convert_by_factor

TIME_UNITS = {
    "ms": 0.001,
    "s": 1.0,
    "min": 60.0,
    "h": 3600.0,
    "day": 86400.0,
    "week": 604800.0,
}


def convert_time(value, from_unit, to_unit):
    if value < 0:
        raise ValueError("Время не может быть отрицательным")
    return convert_by_factor(value, from_unit, to_unit, TIME_UNITS)
