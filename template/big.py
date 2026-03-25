"""Big template: 2 columns x 2 rows on A4. Each cell gets a draw callback."""

from collections.abc import Callable

from reportlab.lib.colors import Color
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas

from .base import (
    FONT_NAME, MARGIN_LEFT, MARGIN_RIGHT, MARGIN_TOP, MARGIN_BOTTOM,
    PAGE_WIDTH, PAGE_HEIGHT, SERIAL_COLOR, SERIAL_FONT_SIZE,
    draw_title, next_filename,
)

COLUMNS = 2
ROWS = 2
CELL_PADDING = 5 * mm

# Each draw_fn receives (canvas, x, y, width, height) where (x, y) is bottom-left of the cell
DrawFn = Callable[[canvas.Canvas, float, float, float, float], None]


def generate_pdf(
    items: list[DrawFn],
    title: str = "",
    output: str | None = None,
    answers: list[str] | None = None,
):
    """Generate a PDF with items arranged in a 2x2 grid. Each item is a draw callback."""
    if output is None:
        output = next_filename()

    usable_width = PAGE_WIDTH - MARGIN_LEFT - MARGIN_RIGHT
    usable_height = PAGE_HEIGHT - MARGIN_TOP - MARGIN_BOTTOM
    col_width = usable_width / COLUMNS
    row_height = usable_height / ROWS

    c = canvas.Canvas(output, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
    draw_title(c, title)

    for i, draw_fn in enumerate(items):
        page_index = i // (COLUMNS * ROWS)
        pos = i % (COLUMNS * ROWS)
        col = pos % COLUMNS
        row = pos // COLUMNS

        if pos == 0 and i > 0:
            c.showPage()
            draw_title(c, title)

        cell_x = MARGIN_LEFT + col * col_width
        cell_y = PAGE_HEIGHT - MARGIN_TOP - (row + 1) * row_height

        # Draw serial number
        c.setFont(FONT_NAME, SERIAL_FONT_SIZE)
        c.setFillColor(SERIAL_COLOR)
        c.drawString(cell_x + 2 * mm, cell_y + row_height - 5 * mm, f"{i + 1}.")

        # Call the draw function with cell bounds (with padding)
        inner_x = cell_x + CELL_PADDING
        inner_y = cell_y + CELL_PADDING
        inner_w = col_width - 2 * CELL_PADDING
        inner_h = row_height - 2 * CELL_PADDING - 3 * mm  # extra space for serial number

        c.setFont(FONT_NAME, 12)
        c.setFillColor(Color(0, 0, 0))
        draw_fn(c, inner_x, inner_y, inner_w, inner_h)

    if answers:
        from .answer import draw_answers_page
        draw_answers_page(c, answers, title)

    c.save()
    print(f"Saved {output} ({page_index + 1} page(s), {len(items)} items)")
