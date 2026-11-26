"""Funniest Forecast for a City That Isn't — make.fun entry.

Writes the winning one-line forecast for the invented city of
Nibblesworth to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output)
and prints it to stdout. No network, no file reads, no secrets —
the entry is a fixed string, and the program's only job is to
deliver it unchanged.
"""

ENTRY = (
    "Good evening, Nibblesworth: clear skies, light breeze, "
    "and one (1) cloud, who has been asked to leave."
)


import os
import sys


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
