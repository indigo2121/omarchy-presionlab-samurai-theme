#!/usr/bin/env python3
"""Sonido de notificación «katana»: desenvainado (roce metálico que sube de tono)
y un brillo corto al final. Síntesis propia, sin muestras externas.
Uso: katana.py <salida.wav>"""
import sys
import wave

import numpy as np

FS = 48000
DUR = 1.8
DRAW = 0.42          # duración del desenvainado (s)
rng = np.random.default_rng(7)
n = int(FS * DUR)
t = np.arange(n) / FS


def svf_bandpass(x, fc, q):
    """Filtro de estado variable con frecuencia central variable por muestra."""
    out = np.empty_like(x)
    low = band = 0.0
    damp = 1.0 / q
    f = 2 * np.sin(np.pi * np.minimum(fc, FS / 6) / FS)
    for i in range(len(x)):
        low += f[i] * band
        high = x[i] - low - damp * band
        band += f[i] * high
        out[i] = band
    return out


def comb(x, delay_ms, fb):
    d = int(FS * delay_ms / 1000)
    y = x.copy()
    for i in range(d, len(y)):
        y[i] += fb * y[i - d]
    return y


noise = rng.standard_normal(n)

# 1) roce del acero contra la vaina: banda que sube de 1,8 a 7,5 kHz
k = np.clip(t / DRAW, 0, 1)
fc = 1800 * (7500 / 1800) ** k
scrape = svf_bandpass(noise, fc, 7.0)
# timbre metálico: peines cortos (resonancias de la hoja)
scrape = (comb(scrape, 0.31, 0.55) + comb(scrape, 0.47, 0.5) + comb(scrape, 0.73, 0.45)) / 3
# grano de la fricción: variación lenta e irregular de la amplitud
grain = np.convolve(rng.standard_normal(n), np.ones(600) / 600, mode='same')
grain = 0.65 + 0.35 * grain / (np.abs(grain).max() + 1e-9)
env = np.where(t < DRAW, (t / DRAW) ** 1.6, np.exp(-7 * (t - DRAW)))
scrape *= env * grain

# 2) aire del movimiento, grave y suave
air = svf_bandpass(rng.standard_normal(n), np.full(n, 700.0), 1.2) * env * 0.35

# 3) brillo corto al salir la hoja (no una campana: decae rápido y es muy agudo)
tt = np.clip(t - DRAW + 0.02, 0, None)
ting = sum(a * np.sin(2 * np.pi * f * tt) for f, a in
           [(5210, 0.5), (5236, 0.45), (7390, 0.35), (9120, 0.25), (11400, 0.15)])
ting *= np.where(t >= DRAW - 0.02, np.exp(-5 * tt) * np.minimum(1, tt / 0.004), 0) * 0.28

sig = scrape / (np.abs(scrape).max() + 1e-9) + air / (np.abs(air).max() + 1e-9) * 0.25 + ting
fade = np.clip((DUR - t) / 0.4, 0, 1)
sig *= fade
sig /= np.abs(sig).max()
pcm = (sig * 0.9 * 32767).astype('<i2')
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(1)
    w.setsampwidth(2)
    w.setframerate(FS)
    w.writeframes(pcm.tobytes())
