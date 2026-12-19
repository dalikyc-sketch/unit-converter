"""Температура (участник 2). Через коэффициент не переводится - нужны формулы."""

TEMPERATURE_UNITS = ["C", "F", "K"]


def _to_celsius(value, unit):
    if unit == "C":
        return value
    if unit == "F":
        return (value - 32) * 5 / 9
    if unit == "K":
        return value - 273.15
    raise ValueError(f"Неизвестная единица: {unit}")


def _from_celsius(value, unit):
    if unit == "C":
        return value
    if unit == "F":
        return value * 9 / 5 + 32
    if unit == "K":
        return value + 273.15
    raise ValueError(f"Неизвестная единица: {unit}")


def convert_temperature(value, from_unit, to_unit):
    if not isinstance(value, (int, float)) or isinstance(value, bool):
        raise TypeError("Значение должно быть числом")
    celsius = _to_celsius(value, from_unit)
    if celsius < -273.15:
        raise ValueError("Температура ниже абсолютного нуля")
    return _from_celsius(celsius, to_unit)
