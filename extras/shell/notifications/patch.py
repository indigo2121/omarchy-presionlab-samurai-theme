#!/usr/bin/env python3
"""PRESIONLAB Samurái: agrega el sonido de katana al servicio de notificaciones.

Se aplica sobre la copia del plugin (omarchy plugin clone omarchy.notifications),
así funciona con la versión de Omarchy que haya instalada. Suena solo con
notificaciones nuevas que se muestran: no con "No molestar" ni cuando una
notificación que ya estaba se actualiza. Uso: patch.py <ruta/Service.qml>
"""
import sys

path = sys.argv[1]
s = open(path).read()
if 'playNotificationSound' in s:
    sys.exit(0)

anchor_prop = '  property bool doNotDisturb: false\n'
anchor_call = '    storePut(row)\n'
assert s.count(anchor_prop) == 1 and s.count(anchor_call) == 1, 'Service.qml cambió: revisar el parche'

s = s.replace(anchor_prop, anchor_prop + '''
  // PRESIONLAB Samurái: sonido de katana para cada notificación nueva
  readonly property string notificationSound: Quickshell.env("HOME") + "/.local/share/sounds/presionlab/katana.oga"
  property double lastSoundAt: 0
  function playNotificationSound() {
    var now = Date.now()
    if (now - lastSoundAt < 400) return   // una ráfaga suena una sola vez
    lastSoundAt = now
    Quickshell.execDetached(["pw-play", notificationSound])
  }
''')
s = s.replace(anchor_call, anchor_call + '''    if (!previous) service.playNotificationSound()
''')
open(path, 'w').write(s)
print('sonido agregado')
