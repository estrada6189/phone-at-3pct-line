"""Your Phone at 3%: one-line comedy entry.

Specificity-first winner (see README for the 10 candidates and pairwise
rounds): the receipt is the charger in the left coat pocket and the
2:47 a.m. screenshots; the escalation is Mom asking about Alex. The line
is 129 characters, inside the 1-140 gate.
"""

import os
from pathlib import Path

LINE = (
    "I'm at 3%: tell the charger in your left coat pocket I died brave, "
    "and hide the 2:47 a.m. screenshots before Mom asks about Alex."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
