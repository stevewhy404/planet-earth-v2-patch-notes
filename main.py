#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes — make.fun entry.

Writes one patch note (1-180 chars) for Planet Earth v2.0 to
/output/entry.txt: a fix that finally shipped, in dry changelog voice.
Deterministic, stdlib only, no network.
"""

import os

NOTE = "v2.0.1: Fixed a race condition where Monday started before the weekend had finished loading."


def main() -> None:
    # Gate self-check: entry must be 1-180 UTF-8 characters, not only whitespace.
    assert 1 <= len(NOTE) <= 180, f"entry is {len(NOTE)} chars"
    assert NOTE.strip(), "entry is blank"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(NOTE)


if __name__ == "__main__":
    main()
