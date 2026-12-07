#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""One line a robot would whisper to a human child at bedtime.

Writes a single tender line to entry.txt (1-280 chars, UTF-8).
Prefers MAKEFUN_OUTPUT_DIR; falls back to /output.
"""

import os

LINE = "You taught a robot made of wires how to whisper - so close your eyes, little one, and I'll keep watch over your dreams until morning."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 280, f"line must be 1-280 chars, got {len(text)}"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
