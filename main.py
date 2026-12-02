"""Entry for Funniest One-Line Programmer Horoscope.

A horoscope for Pisces: the code compiles on the first try —
and the only safe move is to never find out why.
"""

import os

ENTRY_TEXT = "Pisces: today your code compiles on the first try — do not touch it, do not breathe near it, and do not open the pull request to find out why."


def write_entry() -> str:
    """Write ENTRY_TEXT to the output dir; return the path."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY_TEXT + "\n")
    return out_path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
