"""Standup Alibi Sprint entry.

Writes one single-sentence excuse for missing the morning standup
meeting to /output/entry.txt. Deterministic: the same bytes every run.
Python standard library only. The line is 119 characters, inside the
gate of 1 to 180 characters, with no trailing newline.
"""

import os

LINE = (
    "I showed up to standup on time but in the wrong meeting, "
    "and spent nine minutes giving my sprint update to a book club."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
