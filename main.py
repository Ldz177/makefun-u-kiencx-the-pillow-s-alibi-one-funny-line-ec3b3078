#!/usr/bin/env python3
"""The Pillow's Alibi: One Funny Line.

Writes one funny line, spoken by a pillow defending itself for making
its owner late, to /output/entry.txt.
"""

import os

LINE = (
    'I did wake you at 7:04 — you whispered "five more minutes," '
    "clamped me over your ears like a mute button, "
    "then blamed the mute button."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line must be 1-160 chars, got {len(LINE)}"
    for directory in ("/output", "output"):
        try:
            os.makedirs(directory, exist_ok=True)
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
            break
        except OSError:
            continue
    else:
        raise OSError("could not write entry.txt to /output or ./output")
    print(LINE)


if __name__ == "__main__":
    main()
