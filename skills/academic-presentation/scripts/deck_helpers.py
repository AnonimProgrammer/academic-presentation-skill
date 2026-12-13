"""Helpers for building institutional 16:9 decks with python-pptx.

Usage:
    import sys; sys.path.insert(0, "<skill>/scripts")
    from deck_helpers import *
    prs = new_deck("light")
    s = new_slide(prs, "Title", source="Sources...", notes="Speaker notes")
    ...
    prs.save("/mnt/user-data/outputs/deck.pptx")

Choose the theme once per deck with new_deck(theme); do not change it per slide.
"""
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN
from pptx.chart.data import XyChartData, CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION

_KEYS = ["bg", "panel", "head", "text", "accent", "gold", "coral", "green", "muted", "grid"]
_THEMES = {
    "light": ("FFFFFF F2F4F7 DCE6F2 1F2933 1F4E79 8A5A00 A23B3B 2E6B4F 52606D D9DEE5", "Calibri"),
    "navy": ("0B1B33 162B4D 1F4E79 F2F4F8 4FC3F7 F5B841 E57373 81C784 9AA8BF 2A3F63", "Calibri"),
    "charcoal": ("1C2321 26332F 2E6B4F F3F1EC E0A458 6FB58F E57373 B5C99A A9B8B2 3A4A44", "Georgia"),
}
PALETTE = {}
FONT = "Calibri"
TITLE_FONT = "Calibri"
SERIES_COLORS = ["accent", "gold", "coral", "green"]


def set_theme(name="light", title_font=None, body_font=None, **colors):
    """Apply a theme: "light", "navy" or "charcoal". Colour overrides are hex strings."""
    global FONT, TITLE_FONT
    values, theme_title_font = _THEMES[name]
    unknown = set(colors) - set(_KEYS)
    if unknown:
        raise ValueError(f"unknown colour keys: {sorted(unknown)}")
    hexes = dict(zip(_KEYS, values.split()))
    hexes.update(colors)
    PALETTE.update({k: RGBColor.from_string(v) for k, v in hexes.items()})
    FONT = body_font or "Calibri"
    TITLE_FONT = title_font or theme_title_font


set_theme()


def new_deck(theme="light", **overrides):
    set_theme(theme, **overrides)
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    return prs


def _blank(prs):
    return prs.slides.add_slide(prs.slide_layouts[6])


def _style(p, size, bold=False, color=None, italic=False, align=None):
    for r in p.runs:
        r.font.size = Pt(size)
        r.font.bold = bold
        r.font.italic = italic
        r.font.name = FONT
        r.font.color.rgb = color or PALETTE["text"]
    if align is not None:
        p.alignment = align


def tb(s, text, x, y, w, h, size=18, bold=False, color=None, italic=False, align=None):
    """Text box. `text` may be a string or a list of strings (one paragraph each).
    A paragraph starting with '**' is rendered bold and '_' prefix is italic (strip markers)."""
    box = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.word_wrap = True
    lines = text if isinstance(text, list) else [text]
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        b, it = bold, italic
        if line.startswith("**"):
            line, b = line[2:], True
        if line.startswith("_"):
            line, it = line[1:], True
        p.text = line
        p.space_after = Pt(8)
        _style(p, size, b, color and PALETTE.get(color, color), it, align)
    return box


def _title_font(box):
    for p in box.text_frame.paragraphs:
        for r in p.runs:
            r.font.name = TITLE_FONT


def panel(s, x, y, w, h, fill="panel"):
    shp = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    shp.fill.solid()
    shp.fill.fore_color.rgb = PALETTE.get(fill, fill)
    shp.line.fill.background()
    return shp


def new_slide(prs, title, source="", notes=""):
    """Content slide with title, accent rule, optional source footer and speaker notes."""
    s = _blank(prs)
    s.background.fill.solid()
    s.background.fill.fore_color.rgb = PALETTE["bg"]
    _title_font(tb(s, title, 0.6, 0.3, 12.1, 1.05, 28, bold=True))
    panel(s, 0.6, 1.43, 1.2, 0.05, fill="accent")
    if source:
        tb(s, "Sources: " + source, 0.6, 6.85, 12.1, 0.5, 11, color="muted")
    if notes:
        s.notes_slide.notes_text_frame.text = notes
    return s


def title_slide(prs, title, subtitle, notes=""):
    s = _blank(prs)
    s.background.fill.solid()
    s.background.fill.fore_color.rgb = PALETTE["bg"]
    _title_font(tb(s, title, 0.8, 2.2, 11.5, 1.6, 40, bold=True))
    panel(s, 0.8, 3.9, 1.6, 0.06, fill="accent")
    tb(s, subtitle, 0.8, 4.2, 11.5, 1.2, 18, color="muted")
    if notes:
        s.notes_slide.notes_text_frame.text = notes
    return s


def table(s, rows, x, y, w, h, size=14, colw=None):
    shape = s.shapes.add_table(len(rows), len(rows[0]), Inches(x), Inches(y), Inches(w), Inches(h))
    t = shape.table
    if colw:
        for i, cw in enumerate(colw):
            t.columns[i].width = Inches(cw)
    for r, row in enumerate(rows):
        for c, val in enumerate(row):
            cell = t.cell(r, c)
            cell.text = val
            cell.fill.solid()
            cell.fill.fore_color.rgb = PALETTE["head"] if r == 0 else PALETTE["panel"]
            for p in cell.text_frame.paragraphs:
                _style(p, size, bold=(r == 0))
    return t


def _axis_style(ax, title):
    ax.has_title = True
    ax.axis_title.text_frame.text = title
    _style(ax.axis_title.text_frame.paragraphs[0], 12)
    ax.tick_labels.font.size = Pt(11)
    ax.tick_labels.font.color.rgb = PALETTE["text"]
    ax.format.line.color.rgb = PALETTE["muted"]


def xy_chart(s, series, x, y, w, h, xtitle, ytitle, xmin, xmax, ymax=1.05):
    """Native XY line chart. series = [(name, [(x, y), ...]), ...].
    Repeat an x value to draw a vertical step."""
    cd = XyChartData()
    for name, pts in series:
        ser = cd.add_series(name)
        for px, py in pts:
            ser.add_data_point(px, py)
    chart = s.shapes.add_chart(XL_CHART_TYPE.XY_SCATTER_LINES_NO_MARKERS,
                               Inches(x), Inches(y), Inches(w), Inches(h), cd).chart
    _legend(chart)
    _axis_style(chart.category_axis, xtitle)
    _axis_style(chart.value_axis, ytitle)
    chart.category_axis.minimum_scale = xmin
    chart.category_axis.maximum_scale = xmax
    chart.value_axis.minimum_scale = 0
    chart.value_axis.maximum_scale = ymax
    chart.value_axis.major_gridlines.format.line.color.rgb = PALETTE["grid"]
    for i, ser in enumerate(chart.series):
        ser.format.line.color.rgb = PALETTE[SERIES_COLORS[i % len(SERIES_COLORS)]]
        ser.format.line.width = Pt(3)
        ser.smooth = False
    return chart


def bar_chart(s, categories, series, x, y, w, h, ytitle="", horizontal=False):
    """Native clustered bar/column chart. series = [(name, [values...]), ...]."""
    cd = CategoryChartData()
    cd.categories = categories
    for name, vals in series:
        cd.add_series(name, vals)
    kind = XL_CHART_TYPE.BAR_CLUSTERED if horizontal else XL_CHART_TYPE.COLUMN_CLUSTERED
    chart = s.shapes.add_chart(kind, Inches(x), Inches(y), Inches(w), Inches(h), cd).chart
    _legend(chart)
    _axis_style(chart.value_axis, ytitle)
    chart.category_axis.tick_labels.font.color.rgb = PALETTE["text"]
    chart.category_axis.tick_labels.font.size = Pt(12)
    chart.value_axis.major_gridlines.format.line.color.rgb = PALETTE["grid"]
    plot = chart.plots[0]
    plot.has_data_labels = True
    plot.data_labels.font.size = Pt(12)
    plot.data_labels.font.color.rgb = PALETTE["text"]
    for i, ser in enumerate(chart.series):
        ser.format.fill.solid()
        ser.format.fill.fore_color.rgb = PALETTE[SERIES_COLORS[i % len(SERIES_COLORS)]]
    return chart


def _legend(chart):
    chart.has_legend = True
    chart.legend.position = XL_LEGEND_POSITION.BOTTOM
    chart.legend.include_in_layout = False
    chart.legend.font.size = Pt(12)
    chart.legend.font.color.rgb = PALETTE["text"]


def timeline(s, events, x0=1.2, step=1.85, y_line=4.0):
    """Alternating timeline. events = [(label, text), ...]; up to ~7 events."""
    panel(s, 0.8, y_line, 11.7, 0.05, fill="muted")
    for i, (label, text) in enumerate(events):
        cx = x0 + i * step
        dot = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(cx - 0.12), Inches(y_line - 0.08),
                                 Inches(0.24), Inches(0.24))
        dot.fill.solid()
        dot.fill.fore_color.rgb = PALETTE["accent"] if i == 0 else PALETTE["gold"]
        dot.line.fill.background()
        ty = 2.0 if i % 2 == 0 else y_line + 0.4
        tb(s, label, cx - 0.85, ty, 1.7, 0.5, 20, bold=True,
           color="accent" if i == 0 else "gold")
        tb(s, text, cx - 0.85, ty + 0.5, 1.7, 1.6, 12)


def process_flow(s, stages, notes, y=2.0, x0=0.6, total_w=12.1, gap=0.28):
    """Horizontal process diagram: boxes with a short note under each."""
    n = len(stages)
    w = (total_w - gap * (n - 1)) / n
    for i, (st, nt) in enumerate(zip(stages, notes)):
        x = x0 + i * (w + gap)
        panel(s, x, y, w, 1.0, fill="head")
        tb(s, st, x + 0.08, y + 0.2, w - 0.16, 0.7, 16, bold=True)
        tb(s, nt, x + 0.05, y + 1.2, w - 0.1, 2.0, 12, color="muted")


def t_account(s, name, debits, credits, x, y, w=5.0, size=14):
    """Accounting T-account: name on top, debit items left, credit items right.
    debits/credits = lists of strings like 'Cash  5,000'. Balances are for the reader to total."""
    tb(s, name, x, y, w, 0.5, 18, bold=True, color="accent", align=PP_ALIGN.CENTER)
    panel(s, x + w / 2 - 0.01, y + 0.5, 0.02, 2.6, fill="muted")
    panel(s, x, y + 0.5, w, 0.03, fill="muted")
    tb(s, ["Debit"] + debits, x, y + 0.6, w / 2 - 0.1, 2.6, size, color="text")
    tb(s, ["Credit"] + credits, x + w / 2 + 0.1, y + 0.6, w / 2 - 0.1, 2.6, size, color="text")


def kpi_row(s, items, y=2.0, x0=0.6, total_w=12.1, gap=0.3, height=2.4):
    """Row of big-number cards. items = [(value, label), ...]."""
    n = len(items)
    w = (total_w - gap * (n - 1)) / n
    for i, (value, label) in enumerate(items):
        x = x0 + i * (w + gap)
        panel(s, x, y, w, height)
        tb(s, value, x + 0.2, y + 0.3, w - 0.4, 1.1, 36, bold=True, color="accent", align=PP_ALIGN.CENTER)
        tb(s, label, x + 0.2, y + 1.4, w - 0.4, 0.9, 14, color="muted", align=PP_ALIGN.CENTER)


def formula_block(s, formula, explanation, x=0.6, y=1.6, w=12.1, h=1.4):
    """A single key formula with a plain-language explanation under it."""
    panel(s, x, y, w, h)
    tb(s, formula, x + 0.3, y + 0.2, w - 0.6, 0.9, 26, bold=True, color="accent")
    tb(s, explanation, x + 0.3, y + h + 0.2, w - 0.6, 1.2, 16)
