"""Answer page template: compact grid of answers."""

from reportlab.lib.colors import Color
from reportlab.lib.units import mm

from .base import (
    FONT_NAME, MARGIN_LEFT, MARGIN_RIGHT, MARGIN_TOP, MARGIN_BOTTOM,
    PAGE_WIDTH, PAGE_HEIGHT, SERIAL_COLOR, SERIAL_FONT_SIZE,
    draw_title,
)

COLUMNS = 5
FONT_SIZE = 9
LINE_HEIGHT = 16


def draw_answers_page(c, answers: list[str], title: str = ""):
    """Add a new page with answers in a compact grid."""
    c.showPage()
    draw_title(c, title)

    # "Answers" subtitle
    c.setFont(FONT_NAME + "-Bold", 12)
    c.setFillColor(Color(0.4, 0.4, 0.4))
    c.drawCentredString(PAGE_WIDTH / 2, PAGE_HEIGHT - MARGIN_TOP - 5 * mm, "Answers")

    usable_width = PAGE_WIDTH - MARGIN_LEFT - MARGIN_RIGHT
    col_width = usable_width / COLUMNS
    start_y = PAGE_HEIGHT - MARGIN_TOP - 15 * mm

    for i, ans in enumerate(answers):
        col = i // ((len(answers) + COLUMNS - 1) // COLUMNS)
        row = i % ((len(answers) + COLUMNS - 1) // COLUMNS)

        # Simple column-first layout
        rows_per_col = (len(answers) + COLUMNS - 1) // COLUMNS
        col = i // rows_per_col
        row = i % rows_per_col

        x = MARGIN_LEFT + col * col_width + 2 * mm
        y = start_y - row * LINE_HEIGHT

        # Serial number
        c.setFont(FONT_NAME, SERIAL_FONT_SIZE)
        c.setFillColor(SERIAL_COLOR)
        serial = f"{i + 1}."
        c.drawString(x, y, serial)

        # Answer
        serial_w = c.stringWidth(serial, FONT_NAME, SERIAL_FONT_SIZE)
        c.setFont(FONT_NAME, FONT_SIZE)
        c.setFillColor(Color(0, 0, 0))
        c.drawString(x + serial_w + 1.5 * mm, y, ans)
