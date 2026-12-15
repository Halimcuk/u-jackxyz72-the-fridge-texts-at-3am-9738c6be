#!/usr/bin/env python3
"""Write the fridge's dry, slightly needy 3:07am text to entry.txt."""

import os
from pathlib import Path

LINE = (
    "3:07am. that's visit 4 to stare at the leftover lasagna. "
    "it still hasn't become something else. neither have you."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
