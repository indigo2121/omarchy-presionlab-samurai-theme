#!/usr/bin/env python3
"""PRESIONLAB Samurái: genera todas las imágenes del tema desde los vectores.

  samurai-g.txt     samurái (trazado del de Gemini), relleno currentColor
  logo-original.svg logo ORIGINAL de PRESIONLAB (Red Hat Display Light, 0,4 em)

Fondo negro sólido, samurái en rojo intenso y el logo pequeño. Requiere rsvg-convert.
Uso: python3 build.py   (escribe en las carpetas del tema)
"""
import os
import re
import subprocess
import tempfile

HERE = os.path.dirname(os.path.realpath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
BG = '#0a0a0a'
RED = '#ff1414'
GRAY = '#c7c7c7'

SAM_G = open(os.path.join(HERE, 'samurai-g.txt')).read()
SAM_X, SAM_Y, SAM_W, SAM_H = 1625, 213, 2246, 2720          # contorno del samurái
_LOGO = open(os.path.join(HERE, 'logo-original.svg')).read()
LOGO_VB = [float(v) for v in re.search(r'viewBox="([^"]+)"', _LOGO).group(1).split()]
LOGO_PATHS = ''.join(re.findall(r'<path[^>]*/>', _LOGO)).replace('#ee0000', RED)


def samurai(cx, top, height):
    """Samurái de alto `height`, centrado en x=cx, con la parte de arriba en `top`."""
    k = height / SAM_H
    x = cx - SAM_W * k / 2
    return (f'<g transform="translate({x:.2f},{top:.2f}) scale({k:.6f}) translate({-SAM_X},{-SAM_Y})" '
            f'style="color:{RED}">{SAM_G}</g>')


def samurai_at(left, top, height):
    return samurai(left + SAM_W * height / SAM_H / 2, top, height)


def logo(x, bottom_y, width):
    """Logo original de ancho `width`, con su parte izquierda en x y su base en bottom_y."""
    vx, vy, vw, vh = LOGO_VB
    k = width / vw
    return (f'<g transform="translate({x:.2f},{bottom_y - vh * k:.2f}) scale({k:.6f}) translate({-vx},{-vy})">'
            f'{LOGO_PATHS}</g>')


def render(path, w, h, body, bg=BG):
    rect = f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ''
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{rect}{body}</svg>'
    out = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with tempfile.NamedTemporaryFile('w', suffix='.svg', delete=False) as f:
        f.write(svg)
    subprocess.run(['rsvg-convert', '-w', str(w), '-h', str(h), '-o', out, f.name], check=True)
    os.unlink(f.name)
    print(path)


def main():
    # --- Fondos de escritorio 4K (diseño del concepto a 1600x900, escala 2,4)
    W, H, s = 3840, 2160, 2.4
    sh = 640 * s
    sw = SAM_W * sh / SAM_H
    render('backgrounds/1-samurai.png', W, H,
           samurai_at(W - sw - 160 * s, 150 * s, sh) + logo(56 * s, H - 48 * s, 240 * s))
    render('backgrounds/2-samurai-centro.png', W, H,
           samurai(W / 2, 110 * s, sh) + logo((W - 240 * s) / 2, H - 48 * s, 240 * s))
    render('backgrounds/3-samurai-solo.png', W, H, samurai_at(W - sw - 160 * s, 150 * s, sh))

    # --- Pantalla de bloqueo (el campo lo dibuja la pantalla de bloqueo)
    render('lock.png', W, H, samurai(W / 2, 150 * s, 300 * s) + logo((W - 180 * s) / 2, H - 44 * s, 180 * s))

    # --- Plymouth (1920x1080, escala 1,2)
    P, PH, p = 1920, 1080, 1.2
    ply = 'extras/plymouth/presionlab-samurai/'
    foot = logo((P - 180 * p) / 2, PH - 44 * p, 180 * p)
    render(ply + 'bg-boot.png', P, PH, samurai(P / 2, 150 * p, 300 * p) + foot)
    render(ply + 'bg-shutdown.png', P, PH, samurai(P / 2, (PH - 300 * p) / 2, 300 * p) + foot)
    render(ply + 'prompt.png', 384, 24,
           '<text x="192" y="18" text-anchor="middle" font-family="Red Hat Display" font-weight="500" '
           'font-size="16" fill="#8e8e93">Contraseña del disco</text>', bg=None)
    render(ply + 'entry.png', 384, 50, f'<rect x="0" y="49" width="384" height="1" fill="{RED}"/>', bg=None)
    render(ply + 'bullet.png', 14, 14, '<circle cx="7" cy="7" r="7" fill="#f2f2f2"/>', bg=None)
    render(ply + 'cursor.png', 2, 20, f'<rect width="2" height="20" fill="{RED}"/>', bg=None)

    # --- Limine (1920x1080): samurái pequeño arriba; el menú lo dibuja Limine debajo
    render('extras/limine/wallpaper.png', P, PH, samurai(P / 2, 48, 220))


if __name__ == '__main__':
    main()
