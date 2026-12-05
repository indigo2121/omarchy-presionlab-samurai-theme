import type { Register } from 'claude-code'

import { ROBOT_CELLS, ROBOT_COLUMNS, ROBOT_ROWS } from './robot-cells'

// PRESIONLAB Samurái para Claude Code:
// - bienvenida con el robot samurái (la imagen de Gemini tal cual en Ghostty y kitty,
//   que dibujan imágenes; el mismo robot en bloques en las demás, como foot)
// - palabras samurái mientras trabaja
// - la rayita roja de la barra de Omarchy en la línea de estado
const RED = '#ff1414'
const DIM = '#707070'

// La imagen mide 223x256: 7 filas por 13 columnas la dejan con su proporción
const IMAGE_ROWS = 7
const IMAGE_COLUMNS = 13

const WORDS = ['Desenvainando', 'Afilando la hoja', 'Meditando', 'Forjando', 'Templando el acero', 'Afinando el corte']

function pick(seed: string): string {
  let h = 0
  for (const ch of seed) h = (h * 31 + ch.charCodeAt(0)) | 0
  return WORDS[Math.abs(h) % WORDS.length] ?? 'Desenvainando'
}

export const register: Register = on => {
  let drawsImages: boolean | undefined
  let cwd = ''

  on('ui.render', { component: 'Welcome' }, async ($, e, next) => {
    if (e.surface !== 'terminal') return next(e)
    if (drawsImages === undefined) {
      const program = (await $.env.get('TERM_PROGRAM')) ?? ''
      const term = (await $.env.get('TERM')) ?? ''
      const kitty = await $.env.get('KITTY_WINDOW_ID')
      drawsImages = program.toLowerCase() === 'ghostty' || term === 'xterm-ghostty' || kitty !== undefined
    }
    const { Box, Text, Image, Raster } = $.ui.resolve(e)
    const p = e.props
    cwd = p.cwd
    const robot = drawsImages ? (
      <Image
        source={{ file: `${$.plugin.root}/hooks/robot.png`, format: 'png' }}
        columns={IMAGE_COLUMNS}
        rows={IMAGE_ROWS}
        alt="Robot samurái"
      />
    ) : (
      <Raster key="robot" columns={ROBOT_COLUMNS} rows={ROBOT_ROWS} cells={ROBOT_CELLS} />
    )

    return (
      <Box flexDirection="row" alignItems="center" columnGap={3} marginY={1}>
        {robot}
        <Box flexDirection="column">
          <Text>
            <Text bold>Claude Code</Text>
            <Text color={DIM}> v{p.version}</Text>
          </Text>
          <Text color={DIM}>{p.plan ? `${p.model} · ${p.plan}` : p.model}</Text>
          {p.cwd ? <Text color={DIM}>{p.cwd}</Text> : null}
        </Box>
      </Box>
    )
  })

  on('ui.render', { component: 'Spinner' }, ($, e, next) => {
    if (e.props.message !== null) return next(e)
    return next({ ...e, props: { ...e.props, word: pick(e.props.word) } })
  })

  on('ui.render', { component: 'StatusLine' }, async ($, e, next) => {
    // Con un comando de línea de estado propio o administrado, se deja el suyo
    if (e.props.text !== null || e.props.isManaged || e.props.maxRows < 1) return next(e)
    if (!cwd) {
      const pwd = (await $.env.get('PWD')) ?? ''
      const home = (await $.env.get('HOME')) ?? ''
      cwd = home && pwd.startsWith(home) ? `~${pwd.slice(home.length)}` : pwd
    }
    const { Text } = $.ui.resolve(e)
    return (
      <Text>
        <Text color={RED}>━━</Text>
        <Text color={DIM}>{cwd ? `  ${cwd}` : ''}</Text>
      </Text>
    )
  })
}
