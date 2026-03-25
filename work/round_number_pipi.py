"""Generate 100 addition questions where results are round numbers, for younger kids."""

import random
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from template.base import eval_equation
from template.small import generate_pdf


def generate_questions():
    questions = []

    # Two numbers adding to 10
    for _ in range(15):
        a = random.randint(1, 9)
        b = 10 - a
        questions.append(f"{a} + {b} =")

    # Two numbers adding to 20
    for _ in range(15):
        a = random.randint(1, 19)
        b = 20 - a
        questions.append(f"{a} + {b} =")

    # Two numbers adding to 50
    for _ in range(15):
        a = random.randint(1, 49)
        b = 50 - a
        questions.append(f"{a} + {b} =")

    # Two numbers adding to 100
    for _ in range(20):
        a = random.randint(11, 89)
        b = 100 - a
        questions.append(f"{a} + {b} =")

    # Three numbers adding to 10
    for _ in range(10):
        a = random.randint(1, 6)
        b = random.randint(1, 10 - a - 1)
        c = 10 - a - b
        questions.append(f"{a} + {b} + {c} =")

    # Three numbers adding to 100
    for _ in range(10):
        a = random.randint(11, 60)
        b = random.randint(11, 100 - a - 11)
        c = 100 - a - b
        questions.append(f"{a} + {b} + {c} =")

    # Two numbers adding to 1000
    for _ in range(15):
        a = random.randint(101, 899)
        b = 1000 - a
        questions.append(f"{a} + {b} =")

    random.shuffle(questions)
    return questions[:100]


if __name__ == "__main__":
    questions = generate_questions()
    answers = [eval_equation(q) for q in questions]
    generate_pdf(questions, title="Round Numbers - Pipi (Mar 2026)", answers=answers)
