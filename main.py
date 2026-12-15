"""One-line excuse for running late today.

The scene is true to this household: Mili is a 4.5 kg Teddy who
models pet clothes for the family shop, so a shoe is, to him,
inventory. One bank detail only (his weight), the ransom is the
twist, and the last clause is the consequence, not an explanation.
"""

import os

LINE = (
    "I'm late because 4.5 kg Mili ransomed my left shoe "
    "for one new coat, and he does not accept installments."
)


def get_line():
    # 115 characters, inside the 200-character gate.
    return LINE


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(get_line())


if __name__ == "__main__":
    main()
