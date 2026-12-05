#!/usr/bin/env python3
"""Robot samurái de Claude Code, redibujado en pixel art pequeño a partir de la imagen
de Gemini (Gemini_Generated_Image_fq1qpjfq1qpjfq1q.jpeg). Cada carácter de la terminal
lleva dos píxeles (▀ con color de texto arriba y de fondo abajo)."""

PAL = {
    'G': 'f5c542',   # oro (cuernos, emblema)
    'g': 'c9922e',   # oro oscuro
    'T': 'd2693f',   # terracota (casco, cara, armadura)
    't': 'a5482b',   # terracota oscuro (sombras, bordes)
    'L': 'e9905f',   # terracota claro (brillos)
    'K': '141414',   # ojos
    'R': '7a2e1c',   # empuñadura
    'S': 'b4502e',   # vaina
}

ART = [
    'GG.................GG',
    'GGG...............GGG',
    '.GGG.....tTt.....GGG.',
    '..GGG..tTTLTTt..GGG..',
    '...GGG.tTTTTTt.GGG...',
    '....GGGGGGgGGGGGG....',
    'ttt.tttGGgggGGttt.ttt',
    'tLLttTTTTTTTTTTTttLLt',
    '.tt.TTTTTTTTTTTTT.tt.',
    '....TTTKKTTTKKTTT....',
    '....TTTKKTTTKKTTT....',
    '....tTTTTTTTTTTTt....',
    '.tLLtLLLLLLLgLLLtLLt.',
    '.tTTtTgTgTgTggTTtTTt.',
    '..ttTTTTTTTTTTGTtt...',
    '....tggggggggggSt....',
    '....TTTtTTTtTTTtS....',
    '....TTT.TTT.TTT..S...',
    '....TTT.....TTT...S..',
    '....ttt.....ttt....S.',
]


def pixels():
    w = max(len(r) for r in ART)
    return [[PAL.get(ch) for ch in row.ljust(w, '.')] for row in ART]


def cells():
    """Filas de celdas (char, fg, bg) con ▀/▄; None es transparente."""
    px = pixels()
    if len(px) % 2:
        px.append([None] * len(px[0]))
    out = []
    for y in range(0, len(px), 2):
        row = []
        for top, bot in zip(px[y], px[y + 1]):
            if top is None and bot is None:
                row.append((' ', None, None))
            elif bot is None:
                row.append(('▀', top, None))
            elif top is None:
                row.append(('▄', bot, None))
            else:
                row.append(('▀', top, bot))
        out.append(row)
    return out


if __name__ == '__main__':
    import subprocess
    s = 16
    px = pixels()
    h, w = len(px), len(px[0])
    draw = ' '.join(f'-fill "#{c}" -draw "rectangle {x * s},{y * s} {x * s + s - 1},{y * s + s - 1}"'
                    for y, row in enumerate(px) for x, c in enumerate(row) if c)
    subprocess.run(f'magick -size {w * s}x{h * s} xc:"#0a0a0a" {draw} robot.png', shell=True, check=True)
    print(w, 'x', h, 'px →', w, 'columnas x', (h + 1) // 2, 'filas')
