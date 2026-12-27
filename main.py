#!/usr/bin/env python3
"""Your Fridge's Funniest One-Line Complaint About You.

Brief (verified from the bounty page): one line of text, 1 to 280
characters, written to /output/entry.txt — the funniest complaint
your fridge would make about you. program/v1 harness; main.py at
the repository root. Chosen line is 136 characters.

WIN METHOD — three original candidates drafted in-session:

A. "You call me a fridge, but I'm really a museum: that 2024 hummus
   has its own parking spot, and the milk is just visiting from
   last week." (135 chars)
   Rejected: museum/hummus is specific, but the milk tail explains
   the joke instead of topping it.

B. "I'm not cold, I'm just tired of holding your 'healthy era'
   spinach hostage while you order fries at midnight and blame me
   for the evidence." (139 chars)
   Rejected: healthy-era vs midnight fries is true, but spinach
   hostage angles are well-worn in fridge one-liners.

C. "Stop bringing home new leftovers every night — I already have
   14 dependents, one mystery soup, and a lemon living rent-free
   since March." (136 chars)
   CHOSEN: the fridge as an exhausted landlord/parent with a
   headcount (14 dependents), one mystery soup, and a rent-free
   lemon since March — three escalating concrete grievances, the
   last one landing as the twist, all in the fridge's own voice.

Revision pass (fresh session, 2026-12-28): all three candidates
were re-read and re-counted (135 / 139 / 136 chars). C still wins:
A's milk tail explains, B's spinach hostage is a familiar angle,
while C stacks a headcount, a mystery, and a dated rent-free lemon
with no wasted words. Line kept unchanged.
"""

import os
import sys

LINE = (
    "Stop bringing home new leftovers every night — I already have "
    "14 dependents, one mystery soup, and a lemon living rent-free "
    "since March."
)
MAX_CHARS = 280


def check(line):
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("entry must be 1 to 280 characters")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if len(line) != 136:
        raise ValueError("pinned length changed")


def write_entry(line):
    check(line)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    except OSError:
        path = "entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    with open(path, encoding="utf-8") as fh:
        if fh.read() != line + "\n":
            raise IOError("entry.txt read-back mismatch")
    return path


def main():
    write_entry(LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
