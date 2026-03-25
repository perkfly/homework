"""Generate 4 simple rectangle perimeter & area problems for younger kids."""

import random
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from reportlab.lib.colors import Color
from reportlab.lib.units import mm
from template.big import generate_pdf

FONT = "Helvetica"
LABEL_SIZE = 12
PROMPT_SIZE = 11
LINE_COLOR = Color(0.2, 0.2, 0.2)
DIM_COLOR = Color(0.1, 0.1, 0.8)


def rectangle():
    w = random.randint(2, 9)
    h = random.randint(2, 9)

    def draw(c, cx, cy, cw, ch):
        scale = min(cw * 0.5 / w, (ch - 30) * 0.5 / h)
        ox = cx + (cw - w * scale) / 2
        oy = cy + (ch - 30 - h * scale) / 2 + 15

        x0, y0 = ox, oy
        x1, y1 = ox + w * scale, oy + h * scale

        c.setStrokeColor(LINE_COLOR)
        c.setLineWidth(1.5)
        c.rect(x0, y0, w * scale, h * scale, fill=0)

        # Labels
        c.setFont(FONT, LABEL_SIZE)
        c.setFillColor(DIM_COLOR)
        c.drawCentredString((x0 + x1) / 2, y0 - 14, f"{w}m")
        c.drawString(x1 + 6, (y0 + y1) / 2 - 4, f"{h}m")

        # Prompt
        c.setFont(FONT, PROMPT_SIZE)
        c.setFillColor(Color(0, 0, 0))
        c.drawString(cx, cy + 5, f"Perimeter = ____m   Area = ____m²")

    perimeter = 2 * (w + h)
    area = w * h
    return draw, f"P={perimeter}m, A={area}m²"


if __name__ == "__main__":
    results = [rectangle() for _ in range(4)]
    items = [r[0] for r in results]
    answers = [r[1] for r in results]
    generate_pdf(items, title="Geometry - Rectangles - Pipi (Mar 2026)", answers=answers)
