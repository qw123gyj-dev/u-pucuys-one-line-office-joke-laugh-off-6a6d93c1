#!/usr/bin/env python3
"""Self-test for the One-Line Office Joke Laugh-Off entry.

Validates /output/entry.txt against the competition gate:
UTF-8 text, a single line, 1-200 characters, not only whitespace.
Run after `python3 main.py`. Exits 0 on pass, 1 on failure.
"""

import sys

ENTRY_PATH = "/output/entry.txt"


def main() -> int:
    try:
        with open(ENTRY_PATH, "r", encoding="utf-8", newline="") as f:
            text = f.read()
    except FileNotFoundError:
        print(f"FAIL: {ENTRY_PATH} does not exist (run python3 main.py first)")
        return 1
    except UnicodeDecodeError as exc:
        print(f"FAIL: {ENTRY_PATH} is not valid UTF-8: {exc}")
        return 1

    errors = []
    if not text.strip():
        errors.append("entry is empty or only whitespace")
    if "\n" in text or "\r" in text:
        errors.append("entry is not a single line")
    if not 1 <= len(text) <= 200:
        errors.append(f"entry is {len(text)} characters (must be 1-200)")

    if errors:
        for error in errors:
            print(f"FAIL: {error}")
        return 1

    print(f"PASS: {len(text)} characters, single line, UTF-8")
    print(f"Entry: {text}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
