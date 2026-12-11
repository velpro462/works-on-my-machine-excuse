#!/usr/bin/env python3
"""Writes the one-line excuse to /output/entry.txt."""
import os

ENTRY = "It works on my machine \u2014 until the intern double-clicked 'Deploy' at 4:45 p.m. on a Friday and the site went down while the CTO was watching the demo."

def main():
    # Gate: one line, 1-200 chars, not only whitespace.
    assert 1 <= len(ENTRY) <= 200 and ENTRY.strip() and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
