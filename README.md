# Конвертер единиц

Консольный конвертер: длина, масса, температура, время, площадь, скорость.

```
python -m converter.main          # запуск в консоли
python -m converter.gui           # запуск окна
python -m unittest discover -s tests -t . -v   # тесты
bash packaging/build_deb.sh       # сборка .deb (Linux)
./ci.sh main                      # полный цикл CI (Linux)
```

После установки пакета: `unit-converter` (консоль) или `unit-converter-gui` (окно, нужен python3-tk).
