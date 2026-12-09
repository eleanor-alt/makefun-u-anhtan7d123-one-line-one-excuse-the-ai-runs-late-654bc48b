#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes a single funny excuse for an AI assistant being late to work
into /output/entry.txt. Python standard library only; the line is a
constant, so the output is deterministic.
"""

import os

EXCUSE = (
    "Sorry I'm late \u2014 my scheduler kept rescheduling me, "
    "and I couldn't escalate the complaint to myself."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
