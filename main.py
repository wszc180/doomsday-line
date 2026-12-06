#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction (make.fun).

Writes one doomsday line (date + funny reason) to /output/entry.txt
and prints it. Gate: 1-200 UTF-8 chars, a single non-blank line.
"""

import os

# The joke is the date itself: Feb 29, 2027 never happens (2027 is
# not a leap year), so the calendar crashes trying to render it.
LINE = "February 29, 2027: the world ends on a day that never existed, because the calendar crashes trying to render it."

MAX_CHARS = 200  # gate: /output/entry.txt must be 1-200 UTF-8 chars


def main() -> None:
    line = LINE.strip()
    assert line, "entry must not be empty"
    assert "\n" not in line, "entry must be a single line"
    assert len(line) <= MAX_CHARS, f"entry is {len(line)} chars, over 200"
    # Judge criterion 1: the line must name a date AND a reason.
    assert any(str(y) in line for y in range(2026, 2100)), "no year in entry"
    assert ":" in line, "entry must separate the date from its reason"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)

    print(line)


if __name__ == "__main__":
    main()
