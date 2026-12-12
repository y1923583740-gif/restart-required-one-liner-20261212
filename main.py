#!/usr/bin/env python3
"""Entry program for the make.fun bounty
'Restart Required to Update: The Honest One-Line Popup'
(u-bryanphan-restart-required-to-update-the-honest-one-38780de7).

Standard library only: writes the fixed entry line to entry.txt in
the output directory. Every run produces byte-identical output.
"""
import os

LINE = (
    "Restart required to install updates you never asked for: "
    "snooze me and I'll wait until your screen-share starts, "
    "then close all 40 unsaved tabs in front of everyone."
)

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
OUT_NAME = "entry.txt"


def main():
    # Gate accepts 1..199 characters of UTF-8, one line, no trailing
    # newline. Check the exact bytes we are about to write, not just
    # the character count, so a future edit cannot slip past the gate.
    assert 1 <= len(LINE) <= 199, "entry line out of range"
    assert "\n" not in LINE and LINE == LINE.strip()
    assert LINE.encode("utf-8").decode("utf-8") == LINE
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, OUT_NAME), "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
