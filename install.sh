#!/bin/bash
# Instala PRESIONLAB Samurái: tema, vidrio, esquinas rectas, bloqueo, escritorios de la
# barra, sonido de katana en las notificaciones, prompt, ls y fuentes.
# Lo de arranque y apagado va aparte (pide sudo): bash boot.sh
set -euo pipefail

repo="$(dirname "$(realpath "$0")")"
theme_dir="$HOME/.config/omarchy/themes/presionlab-samurai"
plugins_dir="$HOME/.config/omarchy/plugins"
stamp=$(date +%s)

echo "› Tema"
mkdir -p "$theme_dir"
cp -r "$repo"/{colors.toml,hyprland.lua,icons.theme,btop.theme,shell.toml,lock.png,backgrounds} "$theme_dir/"

echo "› Fuentes Red Hat"
mkdir -p "$HOME/.local/share/fonts/RedHat"
cp "$repo"/extras/fonts/*.ttf "$HOME/.local/share/fonts/RedHat/"
fc-cache -f >/dev/null

echo "› Pantalla de bloqueo (igual a la del disco) y escritorios como en Minimal"
for plugin in lock workspaces; do
  id="$USER.$plugin"
  [[ -d $plugins_dir/$id ]] || omarchy plugin clone "omarchy.$plugin" >/dev/null
  cp "$repo"/extras/shell/"$plugin"/*.qml "$plugins_dir/$id/"
done

echo "› Sonido de katana en las notificaciones"
mkdir -p "$HOME/.local/share/sounds/presionlab"
cp "$repo/extras/sounds/katana.oga" "$HOME/.local/share/sounds/presionlab/"
id="$USER.notifications"
[[ -d $plugins_dir/$id ]] || omarchy plugin clone omarchy.notifications >/dev/null
python3 "$repo/extras/shell/notifications/patch.py" "$plugins_dir/$id/Service.qml"

echo "› Íconos rojos en la barra lateral de los diálogos GTK4"
mkdir -p "$HOME/.config/gtk-4.0"
css="$HOME/.config/gtk-4.0/gtk.css"
if ! grep -q "PRESIONLAB Minimal" "$css" 2>/dev/null; then
  [[ -f $css ]] && cp "$css" "$css.bak.$stamp"
  cat "$repo/extras/gtk/gtk-4.0.css" >>"$css"
fi

echo "› Prompt, colores e iconos de ls y fastfetch"
[[ -f $HOME/.config/starship.toml ]] && cp "$HOME/.config/starship.toml" "$HOME/.config/starship.toml.bak.$stamp"
cp "$repo/extras/starship/starship.toml" "$HOME/.config/starship.toml"
mkdir -p "$HOME/.config/eza" "$HOME/.config/fastfetch"
[[ -f $HOME/.config/eza/theme.yml ]] && cp "$HOME/.config/eza/theme.yml" "$HOME/.config/eza/theme.yml.bak.$stamp"
cp "$repo/extras/eza/theme.yml" "$HOME/.config/eza/"
cp "$repo"/extras/fastfetch/{config.jsonc,presionlab.png} "$HOME/.config/fastfetch/"

echo "› Aplicando"
omarchy theme set presionlab-samurai
omarchy hyprland window transparency glassy
omarchy bar background glassy
omarchy restart shell >/dev/null 2>&1 || true

echo
echo "Listo. Para el arranque, el disco y el apagado (pide sudo): bash $repo/boot.sh"
