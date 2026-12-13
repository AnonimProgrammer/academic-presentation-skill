"""Theme helpers for institutional presentations (green-and-charcoal style).

Usage:
    import sys; sys.path.insert(0, "scripts")
    from theme_helpers import *
    s = base("Title", "Section label", source="Source line")
    cards_row(s, [("Head", ["point", "point"])], y=2.0, h=4.0)

Rules built in: Georgia titles, Calibri body, body text 14 pt minimum,
section label above each title, page number in footer, rounded cards.
Set TOTAL to the deck's slide count before building.
"""
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn
from lxml import etree

C = {
    "bg": RGBColor(0x1C, 0x23, 0x21), "panel": RGBColor(0x26, 0x33, 0x2F),
    "panel2": RGBColor(0x2D, 0x3C, 0x37), "green": RGBColor(0x2E, 0x6B, 0x4F),
    "green_lt": RGBColor(0x4E, 0x8F, 0x6E), "text": RGBColor(0xF3, 0xF1, 0xEC),
    "muted": RGBColor(0xA9, 0xB8, 0xB2), "accent": RGBColor(0xE0, 0xA4, 0x58),
}
TF, BF = "Georgia", "Calibri"
TOTAL = 18
prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
BLANK = prs.slide_layouts[6]


def rect(s, x, y, w, h, fill, shape=MSO_SHAPE.RECTANGLE, radius=None):
    shp = s.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    shp.fill.solid(); shp.fill.fore_color.rgb = fill
    shp.line.fill.background()
    if radius is not None:
        shp.adjustments[0] = radius
    return shp


def alpha(shp, pct):
    clr = shp._element.spPr.find(qn("a:solidFill"))[0]
    a = etree.SubElement(clr, qn("a:alpha")); a.set("val", str(int(pct * 1000)))


def text(s, lines, x, y, w, h, size=16, color="text", font=BF, bold=False,
         align=None, anchor=None, space=10):
    box = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame; tf.word_wrap = True
    if anchor: tf.vertical_anchor = anchor
    if isinstance(lines, str): lines = [lines]
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = line; p.space_after = Pt(space)
        if align is not None: p.alignment = align
        for r in p.runs:
            r.font.name = font; r.font.size = Pt(size); r.font.bold = bold
            r.font.color.rgb = C[color]
    return box


def base(title, section, source=None):
    s = prs.slides.add_slide(BLANK)
    s.background.fill.solid(); s.background.fill.fore_color.rgb = C["bg"]
    text(s, section.upper(), 0.6, 0.32, 9, 0.4, 12, color="accent", bold=True)
    text(s, title, 0.6, 0.62, 12.1, 0.85, 30, font=TF, bold=True)
    rect(s, 0.6, 1.5, 0.9, 0.05, C["green_lt"])
    n = len(prs.slides)
    text(s, f"{n} / {TOTAL}", 11.4, 6.95, 1.3, 0.35, 12, color="muted", align=PP_ALIGN.RIGHT)
    if source:
        text(s, "Sources: " + source, 0.6, 6.95, 10.5, 0.4, 12, color="muted")
    return s


def card(s, x, y, w, h, head, body, head_size=20, body_size=16):
    rect(s, x, y, w, h, C["panel"], MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.04)
    rect(s, x, y + 0.25, 0.07, h - 0.5, C["green_lt"])
    text(s, head, x + 0.3, y + 0.25, w - 0.5, 0.8, head_size, color="accent", font=TF, bold=True)
    text(s, body, x + 0.3, y + 1.1, w - 0.5, h - 1.25, body_size)


def cards_row(s, specs, y, h, body_size=16, head_size=20):
    n = len(specs); gap = 0.25
    w = (12.1 - gap * (n - 1)) / n
    for i, (hd, bd) in enumerate(specs):
        card(s, 0.6 + i * (w + gap), y, w, h, hd, bd, head_size, body_size)


def table(s, rows, x, y, w, colw, size=16, row_h=0.7):
    shp = s.shapes.add_table(len(rows), len(rows[0]), Inches(x), Inches(y), Inches(w), Inches(row_h * len(rows)))
    t = shp.table
    for i, cw in enumerate(colw): t.columns[i].width = Inches(cw)
    for r, row in enumerate(rows):
        for c, val in enumerate(row):
            cell = t.cell(r, c); cell.text = val
            cell.fill.solid()
            cell.fill.fore_color.rgb = C["green"] if r == 0 else (C["panel"] if r % 2 else C["panel2"])
            cell.margin_left = Inches(0.15); cell.margin_right = Inches(0.1)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            for p in cell.text_frame.paragraphs:
                for run in p.runs:
                    run.font.name = BF; run.font.size = Pt(size)
                    run.font.bold = (r == 0 or c == 0); run.font.color.rgb = C["text"]
    return t

