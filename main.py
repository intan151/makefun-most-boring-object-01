#!/usr/bin/env python3
"""The Most Boring Object, Reviewed in One Line.

Writes one funny, true, single-line review of a boring everyday object
to /output/entry.txt. Deterministic: the same entry every run.

Entry choice: the rubber band. It is maximally boring and everyday, and
the joke comes from how it really behaves: rubber bands sit forgotten in
a drawer for years holding junk together, dry out, and snap exactly when
you finally need one. The turn lands early ("then snapped") and the last
words sharpen it.
"""

import os

ENTRY = (
    "The rubber band spent nine years holding a drawer of junk together, "
    "unpaid and unthanked, then snapped on the one morning I actually needed it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    # Self-check gate (added after the first verified run; changes nothing
    # about the output): the file must read back byte-identical to ENTRY.
    with open("/output/entry.txt", "r", encoding="utf-8", newline="") as f:
        assert f.read() == ENTRY, "entry.txt does not match ENTRY"


if __name__ == "__main__":
    main()
