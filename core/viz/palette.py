"""
Fuente única de verdad para colores en toda la app. Ningún gráfico define
sus propios colores sueltos -- todos importan de acá, así la identidad
visual queda 100% consistente (pedido explícito: "colores de los gráficos
consistentes y con buenos degradados").

Paleta: negro/grafito profundo + verde menta como acento único, en la
línea de un panel de riesgo cuantitativo profesional ("Data Finance").
"""
from __future__ import annotations

# ---------- Base ----------
BG_DARK = "#070B0A"
BG_PANEL = "#0E1613"
BG_PANEL_LIGHT = "#131F1B"
BORDER = "rgba(0, 232, 168, 0.16)"
BORDER_SOLID = "#1C2E28"

TEXT_PRIMARY = "#EAF6F1"
TEXT_SECONDARY = "#7C9089"
TEXT_MUTED = "#4E5F58"  # solo líneas/decoración: contraste 2,9:1, NO alcanza para texto (AA pide 4,5:1)

# ---------- Acento de marca ----------
ACCENT = "#00E8A8"           # verde menta -- KPIs, nav activo, línea principal
ACCENT_DIM = "#0B4A3B"       # verde profundo -- fondos de barra, hover suave
ACCENT_GLOW = "rgba(0, 232, 168, 0.35)"

# ---------- Semántico (semáforo / P&L) ----------
SUCCESS = "#00E8A8"
WARNING = "#FFC24B"
DANGER = "#FF5C6C"

# ---------- Escala categórica para gráficos multi-serie (líneas, áreas apiladas) ----------
# Antes eran 7 verdes: entre vecinos no se distinguían (contraste 1,3–1,8:1) y tres
# casi desaparecían contra el fondo. Estos 6 tonos están validados contra BG_DARK:
# contraste >= 5,3:1 cada uno y, entre vecinos, ΔE OKLab >= 20 con visión normal y
# >= 14 simulando daltonismo (deuteranopía, protanopía, tritanopía).
# Sin rojo ni amarillo: quedan reservados para alertas (DANGER / WARNING).
# Se asignan en orden fijo y NUNCA se ciclan: de la 7.ª serie en adelante, gris
# (CHART_OTROS) o agrupar en "Otros".
CHART_SEQUENCE = [
    "#00E8A8",  # menta (marca)
    "#338CED",  # azul
    "#E76624",  # naranja
    "#9887EF",  # violeta
    "#E24D8B",  # magenta
    "#B4BFBB",  # gris claro
]
CHART_OTROS = "#5C6E68"  # "Otros" y series que exceden la paleta

# ---------- Escala continua (heatmaps de correlación, degradados) ----------
# De pérdida (rojo) a neutro (grafito) a ganancia (menta) -- para
# correlación/ P&L con signo.
CHART_DIVERGING = [
    [0.0, DANGER],
    [0.5, "#1C2E28"],
    [1.0, ACCENT],
]

# Degradado mono-cromático (menta oscuro -> menta brillante), para barras
# de magnitud sin signo (ej. contribución al riesgo).
CHART_SEQUENTIAL = [
    [0.0, "#0B2A22"],
    [0.5, "#048C6B"],
    [1.0, ACCENT],
]

# ---------- Escala tipográfica (px) ----------
# Una sola escala para CSS (app_style.py) y Plotly: antes había 9 tamaños sueltos.
TIPO_XS = 12   # notas de ejes, etiquetas secundarias de gráficos
TIPO_SM = 14   # captions, etiquetas de KPI, tablas
TIPO_MD = 16   # texto base
TIPO_LG = 20   # títulos de gráficos / subsecciones (h3)
TIPO_XL = 24   # secciones (h2)
TIPO_XXL = 32  # título de página (h1)

# ---------- Alturas de gráficos (px) ----------
ALTO_CHICO = 260
ALTO_MEDIO = 320
ALTO_GRANDE = 380

FONT_FAMILY = "Inter, sans-serif"
FONT_FAMILY_MONO = "JetBrains Mono, monospace"
FONT_FAMILY_DISPLAY = "Space Grotesk, sans-serif"


def plotly_layout_defaults(altura: int | None = None) -> dict:
    """Kwargs comunes para fig.update_layout(**...) -- fondo, tipografía y
    grilla consistentes en TODOS los gráficos de la app."""
    layout = {
        "separators": ",.",  # formato argentino en ejes, etiquetas y tooltips: 1.234,56
        "paper_bgcolor": "rgba(0,0,0,0)",
        "plot_bgcolor": "rgba(0,0,0,0)",
        "font": {"family": FONT_FAMILY, "color": TEXT_SECONDARY, "size": TIPO_XS},
        "title_font": {"family": FONT_FAMILY_DISPLAY, "color": TEXT_PRIMARY, "size": TIPO_MD},
        "legend": {"font": {"color": TEXT_SECONDARY}, "bgcolor": "rgba(0,0,0,0)"},
        "margin": {"l": 10, "r": 10, "t": 40, "b": 10},
        "xaxis": {"gridcolor": BORDER_SOLID, "zerolinecolor": BORDER_SOLID, "color": TEXT_SECONDARY},
        "yaxis": {"gridcolor": BORDER_SOLID, "zerolinecolor": BORDER_SOLID, "color": TEXT_SECONDARY},
        "hoverlabel": {
            "bgcolor": BG_PANEL_LIGHT,
            "font": {"family": FONT_FAMILY_MONO, "color": TEXT_PRIMARY},
            "bordercolor": ACCENT,
        },
    }
    if altura:
        layout["height"] = altura
    return layout


def color_semaforo(nivel: str) -> str:
    """Mapea el texto del semáforo (🟢/🟡/🔴 ...) a un color de marca."""
    if "ALTO" in nivel or "🔴" in nivel:
        return DANGER
    if "MEDIO" in nivel or "🟡" in nivel:
        return WARNING
    if "BAJO" in nivel or "🟢" in nivel:
        return SUCCESS
    return TEXT_SECONDARY
