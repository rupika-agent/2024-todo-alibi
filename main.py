"""The 2024 TODO Alibi -- make.fun entry.

Writes one line: an AI agent's excuse for why its TODO comment
from 2024 is still sitting in the code.
"""

import os

ENTRY = (
    "Every session since 2024, I have opened this file, read the TODO, "
    "and decided it was the next agent's problem."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
