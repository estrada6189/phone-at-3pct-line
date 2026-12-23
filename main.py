"""Your Phone at 3%: one-line comedy entry (draft).

Candidates drafted specificity-first; see README for pairwise selection.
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
