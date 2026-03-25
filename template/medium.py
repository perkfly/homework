"""Medium template: 4 columns x 10 rows of text equations on A4."""

from reportlab.lib.colors import Color
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas

from .base import (
    FONT_NAME, MARGIN_LEFT, MARGIN_RIGHT, MARGIN_TOP, MARGIN_BOTTOM,
    PAGE_WIDTH, PAGE_HEIGHT, SERIAL_COLOR, SERIAL_FONT_SIZE,
    draw_equation, draw_title, next_filename,
)

COLUMNS = 4
ROWS = 10
FONT_SIZE = 12


def generate_pdf(equations: list[str], title: str = "", output: str | None = None, answers: list[str] | None = None):
    """Generate a PDF with equations arranged in a 4x10 grid on A4 paper."""
    if output is None:
        output = next_filename()

    usable_width = PAGE_WIDTH - MARGIN_LEFT - MARGIN_RIGHT
    usable_height = PAGE_HEIGHT - MARGIN_TOP - MARGIN_BOTTOM
    col_width = usable_width / COLUMNS
    row_height = usable_height / ROWS

    c = canvas.Canvas(output, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))

    draw_title(c, title)
    c.setFont(FONT_NAME, FONT_SIZE)

    for i, eq in enumerate(equations):
        page_index = i // (COLUMNS * ROWS)
        pos = i % (COLUMNS * ROWS)
        col = pos // ROWS
        row = pos % ROWS

        if pos == 0 and i > 0:
            c.showPage()
            draw_title(c, title)
            c.setFont(FONT_NAME, FONT_SIZE)

        x = MARGIN_LEFT + col * col_width + 5 * mm
        y = PAGE_HEIGHT - MARGIN_TOP - row * row_height - row_height * 0.6

        # Serial number: smaller and lighter
        c.setFont(FONT_NAME, SERIAL_FONT_SIZE)
        c.setFillColor(SERIAL_COLOR)
        serial = f"{i + 1}."
        c.drawString(x, y, serial)

        # Equation text
        serial_width = c.stringWidth(serial, FONT_NAME, SERIAL_FONT_SIZE)
        c.setFillColor(Color(0, 0, 0))
        draw_equation(c, x + serial_width + 1.5 * mm, y, eq, FONT_SIZE)

    if answers:
        from .answer import draw_answers_page
        draw_answers_page(c, answers, title)

    c.save()
    print(f"Saved {output} ({page_index + 1} page(s), {len(equations)} equations)")
