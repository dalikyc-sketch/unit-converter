"""Консольное меню конвертера (каркас - участник 1).

Каждый участник добавляет свою категорию в словарь CATEGORIES.
"""
import sys

from converter import __version__
from converter.length import LENGTH_UNITS, convert_length
from converter.mass import MASS_UNITS, convert_mass
from converter.temperature import TEMPERATURE_UNITS, convert_temperature
from converter.time_units import TIME_UNITS, convert_time
from converter.area import AREA_UNITS, convert_area
from converter.speed import SPEED_UNITS, convert_speed

# название категории: (функция перевода, список единиц)
CATEGORIES = {
    "Длина": (convert_length, list(LENGTH_UNITS)),
    "Масса": (convert_mass, list(MASS_UNITS)),
    "Температура": (convert_temperature, TEMPERATURE_UNITS),
    "Время": (convert_time, list(TIME_UNITS)),
    "Площадь": (convert_area, list(AREA_UNITS)),
    "Скорость": (convert_speed, list(SPEED_UNITS)),
}


def choose(prompt, options):
    for i, option in enumerate(options, start=1):
        print(f"  {i}. {option}")
    while True:
        answer = input(prompt).strip()
        if answer.isdigit() and 1 <= int(answer) <= len(options):
            return options[int(answer) - 1]
        print("Нет такого пункта, попробуйте ещё раз.")


def main():
    if "--version" in sys.argv:
        print(f"unit-converter {__version__}")
        return
    print(f"Конвертер единиц v{__version__}. Ctrl+C - выход.")
    names = list(CATEGORIES)
    if not names:
        print("Пока нет ни одной категории - их добавят участники в своих ветках.")
        return
    try:
        while True:
            print("\nКатегория:")
            name = choose("Номер категории: ", names)
            func, units = CATEGORIES[name]
            print("Из какой единицы:")
            src = choose("Номер: ", units)
            print("В какую единицу:")
            dst = choose("Номер: ", units)
            try:
                value = float(input("Значение: ").replace(",", "."))
                result = func(value, src, dst)
                print(f"Результат: {value:g} {src} = {result:.6g} {dst}")
            except ValueError as error:
                print(f"Ошибка: {error}")
    except (KeyboardInterrupt, EOFError):
        print("\nДо свидания!")


if __name__ == "__main__":
    main()
