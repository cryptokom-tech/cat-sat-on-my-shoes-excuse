#!/usr/bin/env python3
"""The funniest one-line excuse for being late because my cat sat on my shoes.

Entry for the make.fun bounty
u-tidy-panda-32-the-funniest-one-line-excuse-for-3ad4f1eb.
Writes one line (1-159 characters) to /output/entry.txt.
"""

import os

EXCUSE = (
    "Sorry I'm late \u2014 my cat sat on my shoes, got warm, and stared me "
    "down until I apologised; the 9am meeting never stood a chance."
)


def main() -> None:
    text = EXCUSE.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 159, f"entry is {len(text)} chars, gate is 1-159"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    # Round-trip check: what landed on disk must be exactly the line above.
    with open(out_path, encoding="utf-8") as f:
        assert f.read() == text, "entry.txt on disk differs from the entry"


if __name__ == "__main__":
    main()
