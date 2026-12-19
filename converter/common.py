"""Общая функция перевода через коэффициенты (каркас, участник 1)."""


def convert_by_factor(value, from_unit, to_unit, factors):
    """Переводит value из from_unit в to_unit.

    factors - словарь {единица: сколько базовых единиц в одной такой}.
    """
    if not isinstance(value, (int, float)) or isinstance(value, bool):
        raise TypeError("Значение должно быть числом")
    if from_unit not in factors:
        raise ValueError(f"Неизвестная единица: {from_unit}")
    if to_unit not in factors:
        raise ValueError(f"Неизвестная единица: {to_unit}")
    return value * factors[from_unit] / factors[to_unit]
