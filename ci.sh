#!/bin/bash
# Скрипт непрерывной интеграции (ПР 5, участник 3).
# Использование: ./ci.sh [ветка] [версия]
#   ./ci.sh              -> ветка main, версия из converter/__init__.py
#   ./ci.sh main 1.0.1
set -e

BRANCH="${1:-main}"
VERSION="$2"

info()  { echo -e "\033[1m info: \033[0m $*"; }
ok()    { echo -e "\033[1m done: \033[0m \033[32m $* \033[0m"; }
error() { echo -e "\033[1m ERROR:\033[0m \033[31m $*\033[0m"; exit 1; }

cd "$(dirname "$0")"

info "1. Загрузка актуального состояния с сервера (ветка $BRANCH)"
git fetch origin                || error "git fetch"
git checkout "$BRANCH"          || error "git checkout $BRANCH"
git pull origin "$BRANCH"       || error "git pull"
ok "код обновлён: $(git log -1 --oneline)"

info "2. Сборка проекта и unittest (проверка компиляции всех .py)"
python3 -m compileall -q converter tests || error "ошибка сборки"
ok "сборка"

info "3. Выполнение unittest"
python3 -m unittest discover -s tests -t . -v || error "тесты не прошли"
ok "все тесты прошли"

info "4. Создание установщика (.deb)"
if [ -z "$VERSION" ]; then
    VERSION=$(python3 -c 'import converter; print(converter.__version__)')
fi
./packaging/build_deb.sh "$VERSION" || error "сборка пакета"
DEB="build/unit-converter_${VERSION}_all.deb"
ok "установщик: $DEB"

info "5. Установка приложения"
sudo dpkg -i "$DEB"               || error "установка"
unit-converter --version          || error "приложение не запускается"
ok "приложение установлено, запуск: unit-converter"
