#!/usr/bin/env python3
"""Where the GPS Finally Gives Up.

Writes the one line a navigation device says out loud at the moment it
gives up on you, to /output/entry.txt. Deterministic, standard library
only, no input, no network.
"""

import os

LINE = "I've been taking you in circles for twenty minutes and you only just noticed. I quit."
# 85 characters: a confession (it was leading you in circles all along),
# a jab (you only just noticed), then the resignation itself.


def main() -> None:
    # Gate: the entry must be 1-200 characters of UTF-8 text, one line.
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Self-check: what the grader reads back must be exactly this line.
    with open(os.path.join(out, "entry.txt"), encoding="utf-8") as f:
        assert f.read() == LINE


if __name__ == "__main__":
    main()
