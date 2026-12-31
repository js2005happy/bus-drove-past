#!/usr/bin/env python3
"""One-sentence excuse, spoken by the bus itself.

The bus pleads its case: it saw the wave, but the cord had already
been pulled for the next stop, the timetable was winning, and every
seated passenger was silently voting to keep rolling.
"""

import os

SENTENCE = (
    "I did see you waving, but the lady up front had already pulled "
    "the cord for the next stop, I was four minutes behind and chasing "
    "the timetable like it owed me money, and braking for one man in "
    "slippers felt like a betrayal of everyone already seated."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
