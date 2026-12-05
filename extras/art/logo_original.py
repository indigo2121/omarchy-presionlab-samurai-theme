#!/usr/bin/env python3
"""Logo original de PRESIONLAB (tema Minimal) en vector:
"PRESION" gris claro + "LAB" en el acento, Red Hat Display Light,
espaciado 0,4 em (5,2 px a 13 px en la pantalla de bloqueo de Minimal).
Uso: logo_original.py <RedHatDisplay-Light.ttf> <salida.svg>"""
import sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

font = TTFont(sys.argv[1]); gs = font.getGlyphSet(); cmap = font.getBestCmap()
upm = font['head'].unitsPerEm; size = 100.0; s = size / upm; track = 0.4 * size

def run(text, x0):
    pen = SVGPathPen(gs); bp = BoundsPen(gs); x = x0
    for ch in text:
        g = cmap[ord(ch)]
        gs[g].draw(TransformPen(pen, (s, 0, 0, -s, x, 0)))
        gs[g].draw(TransformPen(bp, (s, 0, 0, -s, x, 0)))
        x += gs[g].width * s + track
    return pen.getCommands(), x, bp.bounds

d1, x1, b1 = run('PRESION', 0)
d2, x2, b2 = run('LAB', x1)
xmin, ymin = min(b1[0], b2[0]), min(b1[1], b2[1]); xmax, ymax = max(b1[2], b2[2]), max(b1[3], b2[3])
vb = f'{xmin:.1f} {ymin:.1f} {xmax - xmin:.1f} {ymax - ymin:.1f}'
open(sys.argv[2], 'w').write(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">
<title>PRESIONLAB</title>
<path fill="#c7c7c7" d="{d1}"/>
<path fill="#ee0000" d="{d2}"/>
</svg>
''')
print(vb)
