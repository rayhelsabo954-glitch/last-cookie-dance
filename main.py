#!/usr/bin/env python3
"""Last Cookie Excuse: write one funny excuse line to entry.txt.

The line frames eating the last Christmas cookie as ending the
family's polite standoff over who should take it.
"""
import os

LINE = (
    "I ate the last cookie to end our polite "
    "'no, you take it' dance; somebody had to fall on it."
)


def main():
    assert 1 <= len(LINE) <= 120, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {path}: {len(LINE)} characters")
    print(LINE)


if __name__ == "__main__":
    main()
