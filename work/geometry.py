"""Generate 4 geometry problems: perimeter & area of real-world compound shapes."""

import random
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from reportlab.lib.colors import Color
from reportlab.lib.units import mm
from template.big import generate_pdf

FONT = "Helvetica"
LABEL_SIZE = 10
PROMPT_SIZE = 11
LINE_COLOR = Color(0.2, 0.2, 0.2)
DIM_COLOR = Color(0.1, 0.1, 0.8)


def _label(c, x, y, text, offset_x=0, offset_y=0):
    """Draw a dimension label."""
    c.setFont(FONT, LABEL_SIZE)
    c.setFillColor(DIM_COLOR)
    c.drawCentredString(x + offset_x, y + offset_y, text)


def _prompt(c, x, y, text):
    """Draw question text."""
    c.setFont(FONT, PROMPT_SIZE)
    c.setFillColor(Color(0, 0, 0))
    c.drawString(x, y, text)


def l_shaped_room():
    """L-shaped swimming pool."""
    # Generate dimensions
    W = random.randint(8, 14)
    H = random.randint(8, 14)
    cw = random.randint(3, W - 3)
    ch = random.randint(3, H - 3)

    def draw(c, cx, cy, w, h):
        scale = min(w * 0.6 / W, (h - 30) * 0.6 / H)
        ox = cx + w * 0.15
        oy = cy + h * 0.3

        # L-shape: full rectangle minus top-right corner
        pts = [
            (0, 0), (W, 0), (W, H - ch),
            (W - cw, H - ch), (W - cw, H), (0, H),
        ]
        sx = [(ox + px * scale, oy + py * scale) for px, py in pts]

        c.setStrokeColor(LINE_COLOR)
        c.setLineWidth(1.5)
        p = c.beginPath()
        p.moveTo(*sx[0])
        for pt in sx[1:]:
            p.lineTo(*pt)
        p.close()
        c.drawPath(p, fill=0, stroke=1)

        # Dimension labels
        _label(c, (sx[0][0] + sx[1][0]) / 2, sx[0][1], f"{W}m", offset_y=-12)
        _label(c, sx[5][0], (sx[0][1] + sx[5][1]) / 2, f"{H}m", offset_x=-12)
        _label(c, (sx[2][0] + sx[3][0]) / 2 , sx[2][1], f"{cw}m", offset_y=-12)
        _label(c, sx[4][0], (sx[3][1] + sx[4][1]) / 2, f"{ch}m", offset_x=-12)

        _prompt(c, cx, cy + h - 8, "Swimming pool (L-shape)")
        _prompt(c, cx, cy + 5, f"Perimeter = ____m   Area = ____m²")

    # L-shape: full rect minus top-right corner
    area = W * H - cw * ch
    perimeter = 2 * (W + H)
    return draw, f"P={perimeter}m, A={area}m²"


def t_shaped_building():
    """T-shaped school building."""
    base_w = random.randint(10, 16)
    base_h = random.randint(3, 5)
    top_w = random.randint(4, base_w - 4)
    top_h = random.randint(4, 8)

    def draw(c, cx, cy, w, h):
        scale = min(w * 0.6 / base_w, (h - 30) * 0.6 / (base_h + top_h))
        ox = cx + w * 0.15
        oy = cy + h * 0.3
        offset = (base_w - top_w) / 2

        # T-shape
        pts = [
            (0, 0), (base_w, 0), (base_w, base_h),
            (offset + top_w, base_h), (offset + top_w, base_h + top_h),
            (offset, base_h + top_h), (offset, base_h), (0, base_h),
        ]
        sx = [(ox + px * scale, oy + py * scale) for px, py in pts]

        c.setStrokeColor(LINE_COLOR)
        c.setLineWidth(1.5)
        p = c.beginPath()
        p.moveTo(*sx[0])
        for pt in sx[1:]:
            p.lineTo(*pt)
        p.close()
        c.drawPath(p, fill=0, stroke=1)

        _label(c, (sx[0][0] + sx[1][0]) / 2, sx[0][1], f"{base_w}m", offset_y=-12)
        _label(c, sx[0][0], (sx[0][1] + sx[7][1]) / 2, f"{base_h}m", offset_x=-14)
        _label(c, (sx[5][0] + sx[4][0]) / 2, sx[4][1], f"{top_w}m", offset_y=6)
        _label(c, sx[4][0], (sx[3][1] + sx[4][1]) / 2, f"{top_h}m", offset_x=14)

        _prompt(c, cx, cy + h - 8, "School building (T-shape)")
        _prompt(c, cx, cy + 5, f"Perimeter = ____m   Area = ____m²")

    area = base_w * base_h + top_w * top_h
    perimeter = 2 * base_h + base_w + 2 * ((base_w - top_w) / 2) + 2 * top_h + top_w
    perimeter = int(perimeter)
    return draw, f"P={perimeter}m, A={area}m²"


def u_shaped_garden():
    """U-shaped garden."""
    W = random.randint(10, 16)
    H = random.randint(8, 12)
    iw = random.randint(3, W - 4)
    ih = random.randint(3, H - 3)
    gap = (W - iw) // 2

    def draw(c, cx, cy, w, h):
        scale = min(w * 0.6 / W, (h - 30) * 0.6 / H)
        ox = cx + w * 0.15
        oy = cy + h * 0.3

        pts = [
            (0, 0), (W, 0), (W, H),
            (gap + iw, H), (gap + iw, H - ih),
            (gap, H - ih), (gap, H), (0, H),
        ]
        sx = [(ox + px * scale, oy + py * scale) for px, py in pts]

        c.setStrokeColor(LINE_COLOR)
        c.setLineWidth(1.5)
        p = c.beginPath()
        p.moveTo(*sx[0])
        for pt in sx[1:]:
            p.lineTo(*pt)
        p.close()
        c.drawPath(p, fill=0, stroke=1)

        _label(c, (sx[0][0] + sx[1][0]) / 2, sx[0][1], f"{W}m", offset_y=-12)
        _label(c, sx[7][0], (sx[0][1] + sx[7][1]) / 2, f"{H}m", offset_x=-12)
        _label(c, (sx[5][0] + sx[4][0]) / 2, sx[4][1], f"{iw}m", offset_y=-12)
        _label(c, sx[3][0], (sx[3][1] + sx[4][1]) / 2, f"{ih}m", offset_x=14)

        _prompt(c, cx, cy + h - 8, "Garden (U-shape)")
        _prompt(c, cx, cy + 5, f"Perimeter = ____m   Area = ____m²")

    area = W * H - iw * ih
    perimeter = 2 * (W + H) + 2 * iw + 2 * ih - 2 * iw
    # U-shape perimeter: bottom W + 2*H + top-left gap + inner-left ih + inner-bottom iw + inner-right ih + top-right gap
    perimeter = W + 2 * H + 2 * ih + iw + (W - iw - 2 * gap) + 2 * gap
    # Simplify: outer bottom + 2 outer sides + 2 inner sides + inner bottom + 2 top segments
    # Actually: W (bottom) + H (left) + gap (top-left) + ih (inner-left down) + iw (inner-bottom) + ih (inner-right up) + (W - gap - iw) (top-right) + H (right) ... wait
    # Let me just compute it correctly from the polygon vertices
    # pts: (0,0) -> (W,0) -> (W,H) -> (gap+iw,H) -> (gap+iw,H-ih) -> (gap,H-ih) -> (gap,H) -> (0,H)
    perimeter = W + H + (W - gap - iw) + ih + iw + ih + gap + H
    return draw, f"P={perimeter}m, A={area}m²"


def plus_shaped_park():
    """Plus/cross-shaped park."""
    arm_w = random.randint(3, 5)
    arm_h = random.randint(3, 6)
    center = random.randint(4, 8)

    def draw(c, cx, cy, w, h):
        total_w = center + 2 * arm_h
        total_h = center + 2 * arm_h
        scale = min(w * 0.55 / total_w, (h - 30) * 0.55 / total_h)
        ox = cx + w * 0.2
        oy = cy + h * 0.25

        a = arm_h
        b = (center - arm_w) / 2 + arm_h
        d = b + arm_w

        pts = [
            (b, 0), (d, 0), (d, a),
            (total_w, a), (total_w, a + arm_w), (d, a + arm_w),
            (d, total_h), (b, total_h), (b, a + arm_w),
            (0, a + arm_w), (0, a), (b, a),
        ]
        sx = [(ox + px * scale, oy + py * scale) for px, py in pts]

        c.setStrokeColor(LINE_COLOR)
        c.setLineWidth(1.5)
        p = c.beginPath()
        p.moveTo(*sx[0])
        for pt in sx[1:]:
            p.lineTo(*pt)
        p.close()
        c.drawPath(p, fill=0, stroke=1)

        _label(c, (sx[0][0] + sx[1][0]) / 2, sx[0][1], f"{arm_w}m", offset_y=-12)
        _label(c, sx[1][0], (sx[1][1] + sx[2][1]) / 2, f"{arm_h}m", offset_x=14)
        _label(c, (sx[2][0] + sx[3][0]) / 2, sx[2][1], f"{center}m", offset_y=-12)

        _prompt(c, cx, cy + h - 8, "Park (plus-shape)")
        _prompt(c, cx, cy + 5, f"Perimeter = ____m   Area = ____m²")

    area = arm_w * (center + 2 * arm_h) + 2 * arm_h * center
    # Plus shape: center square + 4 arms. But arms overlap with center...
    # Actually: 3 rectangles forming a plus = vertical bar + 2 horizontal arms
    # Vertical bar: arm_w × (center + 2*arm_h), horizontal bar: center × arm_w, minus overlap
    # Simpler: plus = center*center area... no.
    # The plus has: vertical strip arm_w wide, total height = center + 2*arm_h
    # horizontal strip arm_w tall, total width = center + 2*arm_h
    # overlap = arm_w * arm_w (the center square)
    total = center + 2 * arm_h
    area = arm_w * total + center * arm_w  # vertical strip + 2 horizontal arms (each center × arm_w minus overlap already counted)
    # Actually: vertical bar area = arm_w * total_h, plus left arm = arm_h * arm_w, plus right arm = arm_h * arm_w
    # But the vertical bar already includes the center. Horizontal = center * arm_w + 2 * arm_h * arm_w, minus the center overlap arm_w * arm_w... this is getting complex.
    # Let me just think of it as: the cross = 2 rectangles overlapping at center
    # rect1: arm_w × (center + 2*arm_h) = vertical
    # rect2: (center + 2*arm_h) × arm_w = horizontal
    # overlap: arm_w × arm_w
    area = 2 * arm_w * (center + 2 * arm_h) - arm_w * arm_w
    perimeter = 12 * arm_h + 4 * (center - arm_w)
    # Perimeter of plus: 4 arms, each contributing 2*arm_h, plus 4 indentations of (center-arm_w)/2 each side = 8 * (center-arm_w)/2
    # Actually for a symmetric plus with arm_w and center:
    # 12 edges total, each arm has 3 exposed edges
    # perimeter = 4 * (arm_w + 2*arm_h) ... no
    # Let me just count from the polygon:
    # Segments: (b,0)-(d,0): arm_w, (d,0)-(d,a): arm_h, (d,a)-(total,a): center, (total,a)-(total,a+arm_w): arm_w,
    # (total,a+arm_w)-(d,a+arm_w): center, (d,a+arm_w)-(d,total): arm_h, (d,total)-(b,total): arm_w,
    # (b,total)-(b,a+arm_w): arm_h, (b,a+arm_w)-(0,a+arm_w): center, (0,a+arm_w)-(0,a): arm_w,
    # (0,a)-(b,a): center, (b,a)-(b,0): arm_h
    perimeter = 4 * arm_w + 4 * arm_h + 4 * center
    return draw, f"P={perimeter}m, A={area}m²"


if __name__ == "__main__":
    results = [l_shaped_room(), t_shaped_building(), u_shaped_garden(), plus_shaped_park()]
    items = [r[0] for r in results]
    answers = [r[1] for r in results]
    generate_pdf(items, title="Geometry - Compound Shapes (Mar 2026)", answers=answers)
