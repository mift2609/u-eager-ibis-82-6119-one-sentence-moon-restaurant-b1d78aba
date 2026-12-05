#!/usr/bin/env python3
"""One-Sentence Moon Restaurant Review.

Writes a single-sentence review of the Moon as a restaurant to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Stdlib only. No network, no reading outside this repository.
"""

import os
import stat

SENTENCE = (
    "The view alone earns five stars \u2014 Earth rising over grey dust "
    "while your fork floats off the table \u2014 but the cheese is "
    "literally the floor, the sommelier has nothing to pour, and the "
    "$250,000 cover charge does not include air."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = SENTENCE.strip()
    if not (1 <= len(text) <= 240):
        raise SystemExit("entry must be 1-240 chars, got %d" % len(text))
    if "\n" in text or text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
