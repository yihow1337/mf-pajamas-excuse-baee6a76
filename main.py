#!/usr/bin/env python3
"""make.fun entry: the funniest one-line excuse for wearing pajamas all day.

The excuse lives in entry.txt (the single source of truth). This program
copies that one line, byte for byte, into the output directory's entry.txt,
so every run produces identical output.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def main() -> None:
    # Read the canonical excuse shipped alongside this script.
    with open(os.path.join(HERE, "entry.txt"), "r", encoding="utf-8") as f:
        text = f.read()

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
