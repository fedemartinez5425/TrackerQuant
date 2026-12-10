"""Gráficos: paleta legible, barras de peso con umbral y etiquetas que no se pisan."""
import pandas as pd

from core.viz import charts
from core.viz import palette as p


def _hex_a_lin(h: str) -> list[float]:
    h = h.lstrip("#")
    c = [int(h[i : i + 2], 16) / 255 for i in (0, 2, 4)]
    return [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]


def _contraste(a: str, b: str) -> float:
    la, lb = (0.2126 * r + 0.7152 * g + 0.0722 * b_ for r, g, b_ in (_hex_a_lin(a), _hex_a_lin(b)))
    return (max(la, lb) + 0.05) / (min(la, lb) + 0.05)


def test_paleta_categorica_se_ve_contra_el_fondo_y_no_usa_colores_de_alerta():
    # WCAG 1.4.11: elementos gráficos >= 3:1 contra el fondo.
    assert all(_contraste(c, p.BG_DARK) >= 3 for c in p.CHART_SEQUENCE)
    assert p.DANGER not in p.CHART_SEQUENCE and p.WARNING not in p.CHART_SEQUENCE
    assert len(set(p.CHART_SEQUENCE)) == len(p.CHART_SEQUENCE)


def test_barras_peso_marca_en_rojo_y_con_icono_lo_que_supera_el_umbral():
    fig = charts.barras_peso({"AAA": 0.10, "BBB": 0.30, "CCC": 0.20}, umbral_alerta=0.25)
    barra = fig.data[0]
    assert list(barra.y) == ["BBB", "CCC", "AAA"]  # de mayor a menor
    assert barra.marker.color[0] == p.DANGER and barra.marker.color[1] == p.ACCENT
    assert barra.text[0].startswith("⚠") and not barra.text[1].startswith("⚠")
    assert any(s.type == "line" for s in fig.layout.shapes)  # línea del umbral


def test_linea_multi_no_cicla_colores_y_separa_etiquetas():
    idx = pd.date_range("2026-01-01", periods=3)
    n = len(p.CHART_SEQUENCE) + 2
    df = pd.DataFrame({f"T{i}": [100.0, 100.0, 100.0 + i * 0.01] for i in range(n)}, index=idx)
    fig = charts.linea_multi(df)
    colores = [t.line.color for t in fig.data]
    assert colores[: len(p.CHART_SEQUENCE)] == p.CHART_SEQUENCE
    assert colores[len(p.CHART_SEQUENCE):] == [p.CHART_OTROS] * 2
    ys = sorted(a.y for a in fig.layout.annotations)
    assert all(b > a for a, b in zip(ys, ys[1:]))  # finales casi iguales: etiquetas separadas


def test_separar_no_mueve_etiquetas_que_ya_estan_lejos():
    df = pd.DataFrame({"a": [0.0, 100.0]})
    assert charts._separar([10.0, 50.0, 90.0], df) == [10.0, 50.0, 90.0]
    assert charts._separar([10.0, 11.0], df) == [10.0, 15.0]
