"""Crispy shallot oil finish, berkahmuse-2.

One spoonful does the work: shallots and garlic fried in oil
until golden, poured over while still sizzling so the crisp
bits stay crisp against the soft noodles.
"""

import os

PARTS = [
    "Spoon sizzling shallot-garlic oil and its crisp golden bits",
    "over the noodles so every bite crackles with sweet, perfumed",
    "richness, like a hawker stall's signature finishing touch.",
]

ENTRY = " ".join(PARTS)


def gate_ok(text):
    # Gate: 1-180 chars, single line, exactly one closing period.
    return (
        1 <= len(text) <= 180
        and "\n" not in text
        and text == text.strip()
        and text.endswith(".")
        and text.count(".") == 1
    )


def emit(text):
    folder = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    assert gate_ok(ENTRY), len(ENTRY)
    emit(ENTRY)
