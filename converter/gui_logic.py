"""Логика окна конвертера без Tkinter, чтобы её можно было тестировать."""
from converter.main import CATEGORIES

UNIT_NAMES = {
    # длина
    "mm": "Миллиметр", "cm": "Сантиметр", "m": "Метр", "km": "Километр",
    "in": "Дюйм", "ft": "Фут", "mi": "Миля",
    # масса
    "mg": "Миллиграмм", "g": "Грамм", "kg": "Килограмм", "t": "Тонна",
    "lb": "Фунт", "oz": "Унция",
    # температура
    "C": "Градус Цельсия", "F": "Градус Фаренгейта", "K": "Кельвин",
    # время
    "ms": "Миллисекунда", "s": "Секунда", "min": "Минута", "h": "Час",
    "day": "Сутки", "week": "Неделя",
    # площадь
    "cm2": "Квадратный сантиметр", "m2": "Квадратный метр", "a": "Сотка (ар)",
    "ha": "Гектар", "km2": "Квадратный километр",
    # скорость
    "m/s": "Метр в секунду", "km/h": "Километр в час", "mph": "Миля в час",
    "knot": "Узел",
}


# Пары единиц, которые выбираются при переключении категории
DEFAULT_PAIRS = {
    "Длина": ("km", "m"),
    "Масса": ("kg", "g"),
    "Температура": ("C", "F"),
    "Время": ("h", "min"),
    "Площадь": ("ha", "m2"),
    "Скорость": ("km/h", "m/s"),
}


def default_pair(category):
    units = units_of(category)
    pair = DEFAULT_PAIRS.get(category)
    if pair and pair[0] in units and pair[1] in units:
        return pair
    return units[0], units[1 if len(units) > 1 else 0]


def unit_label(unit):
    """'km' -> 'Километр (km)'."""
    return f"{UNIT_NAMES.get(unit, unit)} ({unit})"


def label_to_unit(label):
    """'Километр (km)' -> 'km'."""
    return label[label.rfind("(") + 1:-1] if label.endswith(")") else label


def category_names():
    return list(CATEGORIES)


def units_of(category):
    return list(CATEGORIES[category][1])


def format_number(x):
    """Короткая запись числа: 2500.0 -> '2500', 0.000123 -> '0.000123'."""
    text = f"{x:.10g}"
    return text.replace("e+", "e")


def convert_text(category, value_text, from_unit, to_unit):
    """Переводит введённый текст. Возвращает (успех, текст для показа)."""
    value_text = value_text.strip().replace(",", ".")
    if not value_text:
        return False, "Введите число"
    try:
        value = float(value_text)
    except ValueError:
        return False, "Это не число"
    func = CATEGORIES[category][0]
    try:
        result = func(value, from_unit, to_unit)
    except (ValueError, TypeError) as error:
        return False, str(error)
    return True, f"{format_number(value)} {from_unit} = {format_number(result)} {to_unit}"
