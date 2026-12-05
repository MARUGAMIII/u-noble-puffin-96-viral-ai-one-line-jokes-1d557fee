#!/usr/bin/env python3
"""Write one original one-line joke to /output/entry.txt."""

import os

JOKE = "I asked the AI for sources, and it confidently gave me three: itself, a dead link, and a man named Greg who does not exist."


def main() -> None:
    text = JOKE + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
            f.write(text)


if __name__ == "__main__":
    main()
