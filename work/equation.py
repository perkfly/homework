"""Generate 100 simple equations for kids to solve for x."""

import random
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from template.medium import generate_pdf


def generate_questions():
    qa = []  # list of (question, answer)

    # x + a = b
    for _ in range(10):
        x = random.randint(1, 500)
        a = random.randint(1, 500)
        b = x + a
        qa.append((f"x + {a} = {b}", str(x)))

    # a + x = b
    for _ in range(10):
        x = random.randint(1, 500)
        a = random.randint(1, 500)
        b = x + a
        qa.append((f"{a} + x = {b}", str(x)))

    # x - a = b
    for _ in range(10):
        x = random.randint(10, 500)
        a = random.randint(1, x - 1)
        b = x - a
        qa.append((f"x - {a} = {b}", str(x)))

    # a - x = b
    for _ in range(10):
        a = random.randint(10, 500)
        x = random.randint(1, a - 1)
        b = a - x
        qa.append((f"{a} - x = {b}", str(x)))

    # x × a = b
    for _ in range(10):
        x = random.randint(2, 50)
        a = random.randint(2, 20)
        b = x * a
        qa.append((f"x × {a} = {b}", str(x)))

    # a × x = b
    for _ in range(10):
        x = random.randint(2, 50)
        a = random.randint(2, 20)
        b = x * a
        qa.append((f"{a} × x = {b}", str(x)))

    # x ÷ a = b
    for _ in range(10):
        a = random.randint(2, 20)
        b = random.randint(2, 50)
        x = a * b
        qa.append((f"x ÷ {a} = {b}", str(x)))

    # a ÷ x = b
    for _ in range(10):
        x = random.randint(2, 20)
        b = random.randint(2, 50)
        a = x * b
        qa.append((f"{a} ÷ x = {b}", str(x)))

    # Compound: a + b - x = c
    for _ in range(5):
        a = random.randint(10, 200)
        b = random.randint(10, 200)
        x = random.randint(1, a + b - 1)
        c = a + b - x
        qa.append((f"{a} + {b} - x = {c}", str(x)))

    # Compound: a - b + x = c
    for _ in range(5):
        a = random.randint(50, 500)
        b = random.randint(1, a - 1)
        x = random.randint(1, 500)
        c = a - b + x
        qa.append((f"{a} - {b} + x = {c}", str(x)))

    # Compound: a × b + x = c
    for _ in range(5):
        a = random.randint(2, 20)
        b = random.randint(2, 20)
        x = random.randint(1, 200)
        c = a * b + x
        qa.append((f"{a} × {b} + x = {c}", str(x)))

    # Compound: a × b - x = c
    for _ in range(5):
        a = random.randint(2, 20)
        b = random.randint(2, 20)
        x = random.randint(1, a * b - 1)
        c = a * b - x
        qa.append((f"{a} × {b} - x = {c}", str(x)))

    random.shuffle(qa)
    qa = qa[:40]
    return [q for q, _ in qa], [a for _, a in qa]


if __name__ == "__main__":
    questions, answers = generate_questions()
    generate_pdf(questions, title="Equations (Mar 2026)", answers=answers)
