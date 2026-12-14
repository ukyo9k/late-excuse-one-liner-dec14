#!/usr/bin/env python3
"""Write the funniest one-line late excuse to /output/entry.txt."""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late \u2014 my shadow overslept, and showing up "
    "without it felt like arriving half-dressed."
)


def main() -> None:
    output = Path(os.environ.get("OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
