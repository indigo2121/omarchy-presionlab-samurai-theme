#!/bin/bash
# PRESIONLAB Samurái: lo que necesita permisos de administrador (pide sudo).
#   1. Iconos Papirus con carpetas rojas
#   2. Plymouth: contraseña del disco (LUKS), arranque, apagado y reinicio
#      (en lugar de omarchy-splash, y repuesto tras cada actualización de omarchy-settings)
#   3. Limine: menú de arranque con el samurái
# Ejecutar como tu usuario: bash boot.sh
# Para volver a lo de Omarchy: sudo rm /etc/mkinitcpio.conf.d/zz-presionlab-plymouth.conf \
#   /etc/pacman.d/hooks/95-presionlab-plymouth.hook /usr/local/bin/presionlab-plymouth,
#   omarchy refresh limine y sudo omarchy-boot-rebuild
set -euo pipefail

repo="$(dirname "$(realpath "$0")")"
stamp=$(date +%s)

echo "› Iconos Papirus con carpetas rojas"
pacman -Q papirus-icon-theme >/dev/null 2>&1 || sudo pacman -S --needed --noconfirm papirus-icon-theme
bash "$repo/extras/icons/build.sh"
omarchy theme set presionlab-samurai >/dev/null 2>&1 || true

echo "› Plymouth"
sudo install -d /usr/share/plymouth/themes/presionlab-samurai
sudo install -m 644 "$repo"/extras/plymouth/presionlab-samurai/* /usr/share/plymouth/themes/presionlab-samurai/
sudo plymouth-set-default-theme presionlab-samurai
sudo install -m 644 "$repo/extras/plymouth/zz-presionlab-plymouth.conf" /etc/mkinitcpio.conf.d/
sudo install -m 755 "$repo/extras/plymouth/presionlab-plymouth" /usr/local/bin/
sudo install -d /etc/pacman.d/hooks
sudo install -m 644 "$repo/extras/plymouth/95-presionlab-plymouth.hook" /etc/pacman.d/hooks/

echo "› Limine"
conf=/boot/limine.conf
keys="interface_resolution|wallpaper|wallpaper_style|term_margin|interface_branding|interface_branding_color|interface_help_color|interface_help_color_bright|term_background|backdrop|term_palette|term_palette_bright|term_foreground|term_foreground_bright|term_background_bright"
sudo cp "$conf" "$conf.bak.$stamp"
sudo install -m 644 "$repo/extras/limine/wallpaper.png" /boot/presionlab-samurai-limine.png
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
# Quita las opciones de apariencia y pone las nuevas antes de la primera entrada (líneas que empiezan con /)
sudo cat "$conf" | grep -Ev "^[[:space:]]*#?[[:space:]]*($keys):" | grep -Ev '^# (Terminal|Text) colors|^# PRESIONLAB' |
  awk -v f="$repo/extras/limine/limine-colors.conf" '
    BEGIN { while ((getline l < f) > 0) c = c l "\n" }
    !done && /^\// { printf "%s\n", c; done = 1 }
    { print }
    END { if (!done) printf "%s", c }
  ' | cat -s >"$tmp"
sudo install -m 644 "$tmp" "$conf"
# El menú (con los snapshots) siempre visible durante el timeout, sin tener que
# apretar una tecla: Limine 12.11 lo esconde mientras quiet esté en yes.
sudo sed -i -E 's/^quiet:[[:space:]]*yes/quiet: no/' "$conf"

echo "› Regenerando initramfs (tarda un poco)"
if command -v omarchy-boot-rebuild >/dev/null; then
  sudo omarchy-boot-rebuild
elif command -v limine-mkinitcpio >/dev/null; then
  sudo limine-mkinitcpio
else
  sudo mkinitcpio -P
fi

echo
echo "Listo. Lo verás en el próximo reinicio. Copia de limine.conf: $conf.bak.$stamp"
