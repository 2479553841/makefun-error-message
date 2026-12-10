#!/usr/bin/env python3
"""Entry for make.fun's "Funniest Error Message for Real Life Wins".

Writes one funny single-sentence error message about an everyday human
problem, with a realistic error code, to /output/entry.txt.

The joke: a phone full of screenshots saved to remember things that are
already forgotten. Error 507 (Insufficient Storage) is a real HTTP
status code, and it is deadpan: the phone really is out of room, for
exactly the wrong reason. "Saved" does double duty: it is what you do
with a screenshot, and it is what the phone can no longer do.
"""

import os

MESSAGE = (
    "Error 507: Insufficient Storage \u2014 your phone is full of "
    "screenshots you saved to remember things you have already forgotten."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Write exactly the sentence, no trailing newline: the gate reads the
    # file as the entry, and the entry is one sentence.
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(MESSAGE)
    # The grader reads the output as another user: leave it world-readable.
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
