"""Generate 100 math questions where results are round numbers or interesting patterns."""

import random
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from template.base import eval_equation
from template.small import generate_pdf


def round_multiplications():
    """Multiplications that produce round numbers (multiples of 10, 100, 1000)."""
    pairs = []
    # a * b where result is a round number
    candidates = [
        # Pairs producing multiples of 100 or 1000
        (25, 4), (25, 8), (25, 12), (25, 16), (25, 20), (25, 24), (25, 28), (25, 32),
        (25, 36), (25, 40),
        (50, 2), (50, 4), (50, 6), (50, 8), (50, 10), (50, 12), (50, 14), (50, 16),
        (50, 18), (50, 20),
        (125, 4), (125, 8), (125, 16), (125, 24), (125, 32), (125, 40),
        (250, 4), (250, 8), (250, 12), (250, 16), (250, 20),
        # Pairs producing multiples of 10
        (15, 2), (15, 4), (15, 6), (15, 8), (35, 2), (35, 4), (35, 6),
        (45, 2), (45, 4), (45, 6), (55, 2), (55, 4),
        (75, 4), (75, 8), (75, 12),
        (120, 5), (140, 5), (160, 5), (180, 5),
    ]
    for a, b in candidates:
        # Randomly swap order
        if random.random() < 0.5:
            a, b = b, a
        pairs.append(f"{a} × {b} =")
    return pairs


def round_additions():
    """Additions that produce round numbers (multiples of 10 or 100)."""
    equations = []
    # Two numbers adding to 100
    for _ in range(15):
        a = random.randint(11, 89)
        b = 100 - a
        equations.append(f"{a} + {b} =")
    # Two numbers adding to 1000
    for _ in range(10):
        a = random.randint(101, 899)
        b = 1000 - a
        equations.append(f"{a} + {b} =")
    # Three numbers adding to 100
    for _ in range(5):
        a = random.randint(11, 60)
        b = random.randint(11, 100 - a - 11)
        c = 100 - a - b
        equations.append(f"{a} + {b} + {c} =")
    return equations


def interesting_patterns():
    """Multiplications with interesting repeating-digit patterns."""
    equations = []
    patterns = [
        (11, 11), (11, 12), (11, 13), (11, 14), (11, 15),
        (11, 16), (11, 17), (11, 18), (11, 19),
        (111, 111),
        (11, 101), (11, 22), (11, 33), (11, 44), (11, 55),
        (12, 12), (13, 13), (14, 14), (15, 15),
        (99, 99), (99, 11), (99, 101),
        (101, 101),
    ]
    for a, b in patterns:
        if random.random() < 0.5:
            a, b = b, a
        equations.append(f"{a} × {b} =")
    return equations


def combined():
    """Combinations: multi-step expressions mixing addition and multiplication."""
    equations = []
    combos = [
        # Multiply to round, then add
        (25, 4, 50, "+"), (125, 8, 200, "+"), (50, 6, 100, "+"),
        (75, 4, 100, "+"), (25, 8, 300, "+"),
        # Add to round, then multiply
        # expressed as (a + b) * c
    ]
    for a, b, c, op in combos:
        if random.random() < 0.5:
            a, b = b, a
        equations.append(f"{a} × {b} + {c} =")

    # (a + b) * c where a+b is round
    for _ in range(5):
        a = random.randint(11, 89)
        b = 100 - a
        c = random.choice([2, 3, 4, 5])
        equations.append(f"({a} + {b}) × {c} =")

    return equations


def generate_questions():
    questions = []
    questions.extend(round_multiplications())
    questions.extend(round_additions())
    questions.extend(interesting_patterns())
    questions.extend(combined())

    random.shuffle(questions)

    # Trim or pad to exactly 100
    if len(questions) > 100:
        questions = questions[:100]
    elif len(questions) < 100:
        # Pad with more round additions
        while len(questions) < 100:
            a = random.randint(11, 89)
            b = 100 - a
            questions.append(f"{a} + {b} =")

    return questions


if __name__ == "__main__":
    questions = generate_questions()
    answers = [eval_equation(q) for q in questions]
    generate_pdf(questions, title="Round Numbers (Mar 2026)", answers=answers)
