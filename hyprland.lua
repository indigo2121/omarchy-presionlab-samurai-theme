-- PRESIONLAB Samurái: esquinas rectas (estilo terminal), sombra suave y borde de 1 px.
-- La ventana activa lleva el rojo en la esquina superior izquierda y se
-- desvanece en gris hacia el centro. Hyprland pinta el degradado en diagonal
-- sobre todo el borde, así que el rojo queda en esa esquina.
local active_border_color = {
  colors = {
    "rgba(ff1414ee)", "rgba(8a1414aa)", "rgba(ffffff1f)", "rgba(ffffff1f)",
    "rgba(ffffff1f)", "rgba(ffffff1f)", "rgba(ffffff1f)", "rgba(ffffff1f)",
  },
  angle = 45,
}
local inactive_border_color = "rgba(ffffff14)"

hl.config({
  general = {
    border_size = 1,
    col = {
      active_border = active_border_color,
      inactive_border = inactive_border_color,
    },
  },

  group = {
    col = {
      border_active = active_border_color,
      border_inactive = inactive_border_color,
    },
  },

  decoration = {
    rounding = 0,
    rounding_power = 2,
    shadow = {
      enabled = true,
      range = 24,
      render_power = 3,
      color = "rgba(00000073)",
      color_inactive = "rgba(00000040)",
    },
  },
})
