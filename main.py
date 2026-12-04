#!/usr/bin/env python3
"""Telescope for a Bat in One Line — entry program.

Writes one hand-written sales pitch to ``/output/entry.txt``
(or ``$OUTPUT_DIR/entry.txt``). The line is fixed: the same pitch on
every run, so the text the judge reads is exactly the line below.

The pitch: a telescope sold to a bat. A bat is the buyer who needs a
telescope least — famously "blind as a bat", it navigates by echo,
not sight. The line plays it dead straight as a real offer (thing,
price, reason, what's included) and lets the joke land in the last
three words: the one thing a bat actually uses — echo — is pointedly
not included with a device for seeing. The pair is deliberately
fresh: it is not the comb and the bald man retold, not the raincoat
or the candle from the brief, and not the life-jacket-for-a-fish
lines already entered in this bounty. Four candidate lines were
tested locally (telescope/bat, umbrella/bird, parachute/penguin,
sunglasses/mole); this one was kept because it names the buyer
outright, stays dead straight until the final three words, and is
the shortest of the four at 93 characters.

Before writing, the program checks the line against the competition
gate — UTF-8 text of 1 to 199 characters, not only whitespace, all on
one line, with no control characters that could break the judge's
single-line read — and exits without writing anything if the gate
fails. After writing it reads the file back and checks the gate again
on the text actually on disk.
"""

import os
import sys

ENTRY = (
    "Telescope, $49: for the bat who's been missing the stars. "
    "Tripod included, echo not included."
)

GATE_MIN = 1
GATE_MAX = 199


def gate_problems(text):
    """List every way `text` breaks the gate; empty list means it passes."""
    problems = []
    if not text.strip():
        problems.append("entry is blank or only whitespace")
    if not GATE_MIN <= len(text) <= GATE_MAX:
        problems.append(
            "entry is %d characters, gate needs %d-%d"
            % (len(text), GATE_MIN, GATE_MAX)
        )
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    if any(ord(char) < 32 or ord(char) == 127 for char in text):
        problems.append("entry must not contain control characters")
    return problems


def fail(problems, where=""):
    for problem in problems:
        print("gate failure%s: %s" % (where, problem), file=sys.stderr)
    return 1


def main():
    problems = gate_problems(ENTRY)
    if problems:
        return fail(problems)

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)

    with open(path, encoding="utf-8") as handle:
        on_disk = handle.read()
    if on_disk != ENTRY:
        print("entry on disk differs from the pitch", file=sys.stderr)
        return 1
    problems = gate_problems(on_disk)
    if problems:
        return fail(problems, " on disk")

    print(
        "Wrote entry.txt: %d characters (%d bytes)"
        % (len(on_disk), len(on_disk.encode("utf-8")))
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
