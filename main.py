#!/usr/bin/env python3
"""Text From Dad entry: one dad reply, written to /output/entry.txt."""

import os

ENTRY = (
    "Hi 'can I borrow $50,' I'm Dad. We have $50 at home, "
    "and don't touch the thermostat, I just got it perfect."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 160 characters, not only whitespace.
    assert ENTRY.strip()
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
