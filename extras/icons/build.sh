#!/bin/bash
# Crea el tema de iconos "Papirus-Dark-PresionLAB" en ~/.local/share/icons:
# hereda Papirus-Dark y reemplaza las carpetas por las rojas de Papirus,
# recoloreadas al rojo del tema. Requiere el paquete papirus-icon-theme.
set -euo pipefail

src=/usr/share/icons/Papirus
dest="$HOME/.local/share/icons/Papirus-Dark-PresionLAB"

[[ -d $src ]] || { echo "Falta papirus-icon-theme (omarchy pkg add papirus-icon-theme)" >&2; exit 1; }

rm -rf "$dest"
mkdir -p "$dest"

sed -e 's/^Name=.*/Name=Papirus-Dark-PresionLAB/' \
  -e 's/^Comment=.*/Comment=Papirus Dark con carpetas rojas PRESIONLAB/' \
  -e 's/^Inherits=.*/Inherits=Papirus-Dark,breeze-dark,hicolor/' \
  /usr/share/icons/Papirus-Dark/index.theme >"$dest/index.theme"

for places in "$src"/*/places; do
  size=$(basename "$(dirname "$places")")
  mkdir -p "$dest/$size/places"
  for icon in "$places"/folder-red*.svg "$places"/user-red*.svg; do
    [[ -e $icon ]] || continue
    name=$(basename "$icon" | sed -E 's/^(folder|user)-red/\1/')
    # Paleta Papirus roja -> rojo PRESIONLAB
    sed -e 's/#e25252/#ff1414/gI' -e 's/#bf4b4b/#a60000/gI' \
      -e 's/#4f1d1d/#4d0000/gI' -e 's/#e4e4e4/#c7c7c7/gI' \
      "$icon" >"$dest/$size/places/$name"
  done
done

gtk-update-icon-cache -q -f "$dest" 2>/dev/null || true
echo "Iconos listos: Papirus-Dark-PresionLAB"
