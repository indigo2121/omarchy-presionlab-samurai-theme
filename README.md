# PRESIONLAB Samurái

Tema para Omarchy: negro sólido, samurái en rojo intenso (#ff1414), logo original de
PRESIONLAB pequeño, esquinas rectas estilo terminal y vidrio en ventanas y barra.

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

    bash install.sh   # tema, bloqueo, barra, sonido, prompt, ls
    bash boot.sh      # arranque, disco y apagado (pide sudo)

Las imágenes salen de vectores: `python3 extras/art/build.py`.
