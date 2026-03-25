"""Shared utilities for PDF templates."""

from datetime import date
from pathlib import Path

from reportlab.lib.colors import Color
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm

PDF_DIR = Path(__file__).parent.parent / "pdfs"
PAGE_WIDTH, PAGE_HEIGHT = A4

MARGIN_TOP = 15 * mm
MARGIN_BOTTOM = 10 * mm
MARGIN_LEFT = 10 * mm
MARGIN_RIGHT = 10 * mm
FONT_NAME = "Helvetica"
MATH_VAR_FONT = "Times-Italic"
TITLE_FONT_SIZE = 16
SERIAL_FONT_SIZE = 8
SERIAL_COLOR = Color(0.6, 0.6, 0.6)


def next_filename() -> str:
    """Return the next available filename like pdfs/yyyy-mm-dd-01.pdf."""
    PDF_DIR.mkdir(exist_ok=True)
    today = date.today().isoformat()
    seq = 1
    while True:
        path = PDF_DIR / f"{today}-{seq:02d}.pdf"
        if not path.exists():
            return str(path)
        seq += 1


def eval_equation(eq: str) -> str:
    """Evaluate an equation string like '25 × 4 =' and return the answer."""
    expr = eq.rstrip(" =").replace("×", "*").replace("÷", "/")
    return str(int(eval(expr)))


def draw_title(c, title: str):
    """Draw centered bold title at top of page."""
    if title:
        c.setFont(FONT_NAME + "-Bold", TITLE_FONT_SIZE)
        c.setFillColor(Color(0, 0, 0))
        c.drawCentredString(PAGE_WIDTH / 2, PAGE_HEIGHT - MARGIN_TOP + 3 * mm, title)


def draw_equation(c, x, y, text, font_size):
    """Draw equation with letters in italic math font and rest in regular font."""
    cursor = x
    for ch in text:
        if ch.isalpha():
            c.setFont(MATH_VAR_FONT, font_size)
        else:
            c.setFont(FONT_NAME, font_size)
        c.drawString(cursor, y, ch)
        cursor += c.stringWidth(ch, c._fontname, c._fontsize)
