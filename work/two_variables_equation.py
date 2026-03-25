"""Generate simple two-variable linear equation systems for kids."""

import random
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from reportlab.lib.colors import Color
from reportlab.lib.units import mm
from template.base import FONT_NAME, MATH_VAR_FONT, draw_equation
from template.big import generate_pdf

FONT_SIZE = 16
ANSWER_SIZE = 13


def _format_term(coeff, var):
    """Format a term like 2x, x, 3y, y."""
    if coeff == 1:
        return var
    return f"{coeff}{var}"


def _format_equation(a, b, c):
    """Format ax + by = c."""
    parts = []
    if a == 1:
        parts.append("x")
    else:
        parts.append(f"{a}x")

    if b == 1:
        parts.append(" + y")
    else:
        parts.append(f" + {b}y")

    parts.append(f" = {c}")
    return "".join(parts)


def make_system():
    """Generate a system of 2 equations with small positive integer solutions."""
    # Pick nice solutions first
    x = random.randint(1, 20)
    y = random.randint(1, 20)

    # Generate two linearly independent equations with small positive coefficients
    while True:
        a1 = random.randint(1, 5)
        b1 = random.randint(1, 5)
        a2 = random.randint(1, 5)
        b2 = random.randint(1, 5)
        # Ensure linearly independent
        if a1 * b2 != a2 * b1:
            break

    c1 = a1 * x + b1 * y
    c2 = a2 * x + b2 * y

    eq1 = _format_equation(a1, b1, c1)
    eq2 = _format_equation(a2, b2, c2)

    def draw(c, cx, cy, w, h):
        # Draw the brace/bracket
        mid_y = cy + h * 0.55
        line_gap = 28

        # Left brace using a simple curly bracket character
        c.setFont(FONT_NAME, 40)
        c.setFillColor(Color(0.3, 0.3, 0.3))
        c.drawString(cx, mid_y - 18, "{")

        # Equations
        eq_x = cx + 20
        c.setFillColor(Color(0, 0, 0))
        draw_equation(c, eq_x, mid_y + line_gap / 2, eq1, FONT_SIZE)
        draw_equation(c, eq_x, mid_y - line_gap / 2 - FONT_SIZE + 4, eq2, FONT_SIZE)

        # Answer blanks
        c.setFont(FONT_NAME, ANSWER_SIZE)
        c.setFillColor(Color(0, 0, 0))
        answer_y = cy + 15
        c.setFont(MATH_VAR_FONT, ANSWER_SIZE)
        c.drawString(cx + 10, answer_y, "x")
        c.setFont(FONT_NAME, ANSWER_SIZE)
        c.drawString(cx + 22, answer_y, "= ______")
        c.setFont(MATH_VAR_FONT, ANSWER_SIZE)
        c.drawString(cx + w * 0.4, answer_y, "y")
        c.setFont(FONT_NAME, ANSWER_SIZE)
        c.drawString(cx + w * 0.4 + 12, answer_y, "= ______")

    return draw, f"x={x}, y={y}"


if __name__ == "__main__":
    results = [make_system() for _ in range(4)]
    items = [r[0] for r in results]
    answers = [r[1] for r in results]
    generate_pdf(items, title="Two-Variable Equations (Mar 2026)", answers=answers)
