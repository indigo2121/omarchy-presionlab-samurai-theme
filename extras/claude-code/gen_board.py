#!/usr/bin/env python3
"""Mesa de concepto: Claude Code en la terminal con el samurái y el logo en bloques."""
import json
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.realpath(__file__)))
from mascot import VARIANTS, rects

HERE = os.path.dirname(os.path.realpath(__file__))
ART = json.load(open(os.path.join(HERE, 'art.json')))
OUT = os.path.join(HERE, '..', 'samcanvas', 'project', 'SamClaudeCode.dc.html')

CW, CH = 7.8, 17          # celda de la terminal (JetBrains Mono 13 px)
W, H = 1600, 900
RED = '#ff1414'


def is_bg(c):
    return max(int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16)) < 0x1c


def blocks(art, label):
    """Cada carácter ▀ lleva dos píxeles: arriba (color del texto) y abajo (fondo)."""
    w, h, px = art['w'], art['h'], art['px']
    rows = (h + 1) // 2
    rects = []
    for y in range(h):
        for x in range(w):
            c = px[y][x]
            if not is_bg(c):
                rects.append(f'<rect x="{x * CW:.1f}" y="{y * CH / 2:.1f}" width="{CW + 0.3:.1f}" height="{CH / 2 + 0.3:.1f}" fill="#{c}"></rect>')
    return (f'<svg role="img" aria-label="{label}" width="{w * CW:.0f}" height="{rows * CH}" '
            f'viewBox="0 0 {w * CW:.1f} {rows * CH}" style="display: block; shape-rendering: crispEdges">{"".join(rects)}</svg>')


from samurobot import pixels as robot_pixels
RPX = robot_pixels()
mrects = ''.join(f'<rect x="{x * CW:.2f}" y="{y * CH / 2:.2f}" width="{CW + 0.3:.2f}" height="{CH / 2 + 0.3:.2f}" fill="#{c}"></rect>'
                 for y, row in enumerate(RPX) for x, c in enumerate(row) if c)
RW, RR = len(RPX[0]), (len(RPX) + 1) // 2
mascot = (f'<svg role="img" aria-label="Robot de Claude Code vestido de samurái" width="{RW * CW:.0f}" height="{RR * CH}" '
          f'viewBox="0 0 {RW * CW:.1f} {RR * CH}" style="display: block; shape-rendering: crispEdges">{mrects}</svg>')
logo = blocks(ART['logo'], 'PRESIONLAB')
sam_rows = 4

L = 'style="height: 17px; white-space: pre"'
dim = 'color: #707070'
inner = f'''<div style="width: {W}px; height: {H}px; position: relative; overflow: hidden; background: #0a0a0a; font-family: 'JetBrains Mono', ui-monospace, monospace; font-size: 13px; line-height: 17px; color: #c7c7c7">
<div style="position: absolute; left: 40px; top: 30px; width: 1520px; height: 840px; box-sizing: border-box; padding: 14px 18px; background: rgba(16,16,16,0.85); box-shadow: 0 8px 24px rgba(0,0,0,0.45)">
  <div style="display: flex; align-items: center; gap: {2 * CW:.0f}px">
    {mascot}
    <div>
      <div {L}><span style="color: #f2f2f2; font-weight: 700">Claude Code</span> <span style="{dim}">v2.1.337</span></div>
      <div {L}><span style="{dim}">Opus 5.5 · Claude Max</span></div>
      <div {L}><span style="{dim}">~/Work</span></div>
    </div>
  </div>
  <div style="margin-top: 17px; {{{{logoShow}}}}">{logo}</div>
  <div {L}> </div>
  <div style="height: 17px; white-space: pre; background: #1a1a1a; color: #e0e0e0"><span style="{dim}">&gt; </span>Instala el tema Samurái en la laptop</div>
  <div {L}> </div>
  <div {L}><span style="color: #f2f2f2">●</span> Reviso el instalador y lo ejecuto.</div>
  <div {L}> </div>
  <div {L}><span style="color: {RED}">●</span> <span style="font-weight: 700">Bash</span>(bash install.sh)</div>
  <div {L}><span style="{dim}">  ⎿  </span>› Tema</div>
  <div {L}>     › Fuentes Red Hat</div>
  <div {L}><span style="{dim}">     … +9 lines (ctrl+o to expand)</span></div>
  <div {L}> </div>
  <div {L}><span style="color: {RED}">✻</span> <span style="color: {RED}">{{{{palabra}}}}…</span> <span style="{dim}">(14s · ↓ 1.2k tokens · esc to interrupt)</span></div>
  <div {L}> </div>
  <div style="border-top: 1px solid #333; border-bottom: 1px solid #333; padding: 4px 0">
    <div {L}><span style="{dim}">&gt; </span><span style="display: inline-block; width: {CW:.1f}px; height: 15px; vertical-align: -3px; background: {RED}"></span></div>
  </div>
  <div style="height: 17px; white-space: pre; display: flex; justify-content: space-between; margin-top: 2px">
    <span><span style="display: inline-block; width: 18px; height: 3px; vertical-align: 3px; background: {RED}"></span>  <span style="{dim}">~/Work · Opus 5.5 · samurái</span></span>
    <span style="{dim}">? for shortcuts</span>
  </div>
</div>
</div>
'''

HEAD = '''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>Claude Code · Samurái</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700&amp;display=swap" rel="stylesheet">
<style>body{margin:0}</style>
</helmet>
'''
TAIL = '''</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"palabra":{"editor":"enum","options":["Desenvainando","Afilando la hoja","Meditando","Forjando"],"default":"Desenvainando"},"logo":{"editor":"boolean","default":false},"$preview":{"width":1600,"height":900}}'>
class Component extends DCLogic {
  renderVals() {
    return { palabra: this.props.palabra ?? 'Desenvainando', logoShow: (this.props.logo ?? false) ? '' : 'display: none' };
  }
}
</script>
</body>
</html>
'''
open(OUT, 'w').write(HEAD + inner + TAIL)
print(OUT, len(HEAD + inner + TAIL), 'samurai rows', sam_rows)
