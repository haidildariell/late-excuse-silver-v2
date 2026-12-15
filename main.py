#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late - make.fun entry."""
import os

LINE = (
    "Sorry I'm late \u2014 my six-year-old glued my keys into her art "
    "project, titled it \"Dad Can't Leave,\" and charged one cookie "
    "for the scissors."
)


def _write_best_effort(path):
    try:
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        pass


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        pass
    _write_best_effort(os.path.join(out_dir, "entry.txt"))
    _write_best_effort("entry.txt")
    print(LINE)


if __name__ == "__main__":
    main()
