#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off entry.

Writes a single original joke about office life to /output/entry.txt,
as the competition harness requires. One line, 92 characters, no
trailing newline: exactly the joke, nothing else.
"""

import os

JOKE = "My commute is the only meeting I can't decline, reschedule, or pretend my Wi-Fi died during."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
