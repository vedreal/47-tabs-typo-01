#!/usr/bin/env python3
"""47 Tabs, One Typo — writes the one-liner to /output/entry.txt."""

import os

LINE = "I opened 47 tabs to fix one typo because deleting a single letter without a committee felt like murder."


def main():
    # The gate allows 1 to 200 characters; keep the line inside it.
    line = LINE.strip()
    assert 1 <= len(line) <= 200, f"line is {len(line)} chars, outside the 1-200 gate"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
