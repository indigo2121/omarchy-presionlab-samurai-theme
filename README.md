# PRESIONLAB Samurái

Tema para Omarchy: negro sólido, samurái en rojo intenso (#ff1414), logo original de
PRESIONLAB pequeño, esquinas rectas estilo terminal y vidrio en ventanas y barra.

![Escritorio](capturas/escritorio.png)

| Fondo | Bloqueo |
| --- | --- |
| ![Fondo con el samurái](capturas/fondo.png) | ![Bloqueo](capturas/bloqueo.png) |
| **Terminal** | **Menú de arranque (fondo)** |
| ![Terminal](capturas/terminal.png) | ![Arranque](capturas/arranque.png) |

*In English: a solid black Omarchy theme with a red samurai, sharp corners and glass windows. Install the colors and
wallpapers with the first command below, or everything with `install.sh`.*

## Qué incluye

- **Escritorio**: fondo con el samurái a la derecha y el logo abajo a la izquierda
  (`backgrounds/`; también centrado y sin logo).
- **Barra**: escritorios como rayitas (1–3 siempre; los demás solo si existen).
- **Bloqueo** y **contraseña del disco**: samurái, "Contraseña" y una raya roja, sin caja.
- **Arranque (Limine)**: samurái pequeño arriba y el menú debajo.
- **Apagado y reinicio**: solo el samurái y el logo; nada que el sistema no muestre.
- Desde Omarchy 4.6 el arranque lo dibuja su propia pantalla (omarchy-splash), que solo
  toma colores. `boot.sh` vuelve a poner Plymouth con el samurái
  (`/etc/mkinitcpio.conf.d/zz-presionlab-plymouth.conf`) y deja un gancho de pacman
  que lo repone cuando una actualización de omarchy-settings lo devuelve al de Omarchy.
- **Notificaciones**: suenan con una katana (`extras/sounds/katana.py` la genera).
- **Archivos**: Folio, el explorador de Omarchy, que toma el rojo del tema; `ls` con
  iconos de carpeta en rojo.

## Instalar

Solo colores, fondos y bordes:

```bash
omarchy theme install https://github.com/indigo2121/omarchy-presionlab-samurai-theme
```

Completo (tema, bloqueo, barra, sonido, prompt e íconos de `ls`):

```bash
git clone https://github.com/indigo2121/omarchy-presionlab-samurai-theme ~/Work/omarchy-presionlab-samurai-theme
cd ~/Work/omarchy-presionlab-samurai-theme
bash install.sh
```

`install.sh` guarda copia del prompt, de los colores de `ls` y del CSS de GTK que ya tengas. **Reemplaza sin copia** la
configuración de fastfetch (`~/.config/fastfetch/config.jsonc`): guárdala antes si la tienes a tu gusto.

Arranque, contraseña del disco y apagado (opcional, pide sudo):

```bash
bash boot.sh
```

> `boot.sh` cambia el arranque del equipo (Plymouth, Limine e initramfs). Deja copia de `limine.conf`, pero ten a mano
> una memoria de rescate antes de usarlo.

## Desinstalar

- Tema: `omarchy theme set <otro>` y borra `~/.config/omarchy/themes/presionlab-samurai`.
- Barra, bloqueo y notificaciones: borra `~/.config/omarchy/plugins/<tu-usuario>.{workspaces,lock,notifications}` y
  corre `omarchy refresh shell` (devuelve toda la barra a la de Omarchy).
- Arranque: los pasos están al principio de [`boot.sh`](boot.sh).

## Estructura

| Carpeta | Qué hay |
| --- | --- |
| `colors.toml`, `hyprland.lua`, `shell.toml`, `btop.theme`, `icons.theme` | El tema de Omarchy |
| `backgrounds/`, `lock.png` | Fondos |
| `extras/art/` | Los vectores; `python3 extras/art/build.py` vuelve a crear las imágenes |
| `extras/shell/` | Escritorios de la barra, bloqueo y sonido de las notificaciones |
| `extras/plymouth/`, `extras/limine/` | Disco, arranque y apagado |
| `extras/sounds/` | La katana y el programa que la genera |
| `extras/claude-code/` | Extra opcional: bienvenida con un robot samurái para Claude Code. No lo instala `install.sh` |
| `extras/{starship,eza,fastfetch,gtk,icons,fonts}/` | Prompt, `ls`, Acerca de, GTK, íconos y fuentes |

## Licencias

- `extras/shell/` parte de archivos de [Omarchy](https://github.com/omacom/omarchy), licencia MIT: [`licencias/OMARCHY-MIT.txt`](licencias/OMARCHY-MIT.txt).
- Red Hat Display y Red Hat Mono, licencia SIL OFL: [`licencias/RED-HAT-OFL.txt`](licencias/RED-HAT-OFL.txt).
- El nombre y el logo PRESIONLAB son de PRESIONLAB. © 2026 PRESIONLAB.
- El samurái y el robot parten de imágenes creadas con inteligencia artificial (Gemini). El robot es un dibujo de
  aficionado: este proyecto no está afiliado a Anthropic ni a Omarchy.
