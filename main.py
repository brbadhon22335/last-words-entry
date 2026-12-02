"""Last Words at 1 Percent.

Writes the phone's own last words as its battery hits 1% to
/output/entry.txt (or MAKEFUN_OUTPUT_DIR outside the grader).
One line, under 200 characters, in the phone's voice: a proud
little survivor, indignant about dying quietly instead of
dramatically. No charger-begging, no recycled jokes.
"""

import os

LINE = (
    "Final report: 312 drops survived, 0 cracks, and I die like "
    "this \u2014 quietly, on a Tuesday, at 1%. Rude."
)


def main() -> None:
    # The gate needs 1-200 characters of non-whitespace text; fail
    # loudly here rather than handing in an invalid entry.
    assert 1 <= len(LINE) <= 200 and LINE.strip(), "entry out of gate range"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
