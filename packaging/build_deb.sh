#!/bin/bash
# Сборка deb-пакета (ПР 4, участник 2).
# Использование: ./packaging/build_deb.sh [версия]
set -e

NAME="unit-converter"
VERSION="${1:-$(python3 -c 'import converter; print(converter.__version__)')}"
OUT_DIR="build"
DEB_FILE="$OUT_DIR/${NAME}_${VERSION}_all.deb"

# Собираем во временной папке Linux: на диске C: (/mnt/c) у файлов права 777,
# а dpkg-deb требует права не шире 755.
WORK_DIR="$(mktemp -d)"
trap 'rm -rf "$WORK_DIR"' EXIT
PKG_DIR="$WORK_DIR/${NAME}_${VERSION}_all"

echo "== Сборка ${NAME} ${VERSION} =="

# 1. Код приложения -> /usr/lib/unit-converter/converter
mkdir -p "$PKG_DIR/usr/lib/$NAME"
cp -r converter "$PKG_DIR/usr/lib/$NAME/"
find "$PKG_DIR" -name "__pycache__" -type d -prune -exec rm -rf {} +

# 2. Команда запуска -> /usr/bin/unit-converter
mkdir -p "$PKG_DIR/usr/bin"
cat > "$PKG_DIR/usr/bin/$NAME" <<SCRIPT
#!/bin/sh
cd /usr/lib/$NAME && exec python3 -m converter.main "\$@"
SCRIPT
chmod 755 "$PKG_DIR/usr/bin/$NAME"

# 2б. Окно программы -> /usr/bin/unit-converter-gui и ярлык в меню приложений
cat > "$PKG_DIR/usr/bin/$NAME-gui" <<SCRIPT
#!/bin/sh
cd /usr/lib/$NAME && exec python3 -m converter.gui "\$@"
SCRIPT
chmod 755 "$PKG_DIR/usr/bin/$NAME-gui"
mkdir -p "$PKG_DIR/usr/share/applications"
cat > "$PKG_DIR/usr/share/applications/$NAME.desktop" <<DESKTOP
[Desktop Entry]
Type=Application
Name=Конвертер единиц
Comment=Перевод длины, массы, температуры, времени, площади и скорости
Exec=$NAME-gui
Icon=accessories-calculator
Terminal=false
Categories=Utility;
DESKTOP

# 3. Паспорт пакета DEBIAN/control
mkdir -p "$PKG_DIR/DEBIAN"
cat > "$PKG_DIR/DEBIAN/control" <<CONTROL
Package: $NAME
Version: $VERSION
Section: utils
Priority: optional
Architecture: all
Depends: python3
Recommends: python3-tk
Maintainer: Unit Converter Team <team@example.com>
Description: Конвертер единиц измерения
 Консольный конвертер длины, массы, температуры, времени, площади и скорости.
CONTROL

# 4. Права и сборка .deb
chmod -R u=rwX,go=rX "$PKG_DIR"
chmod 755 "$PKG_DIR/usr/bin/$NAME" "$PKG_DIR/usr/bin/$NAME-gui"
mkdir -p "$OUT_DIR"
dpkg-deb --build --root-owner-group "$PKG_DIR" "$DEB_FILE"
echo "Готово: $DEB_FILE"
