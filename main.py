#!/usr/bin/env python3
"""One-sentence Moon restaurant review (make.fun entry).

Writes a single-sentence review of the Moon as a restaurant to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt). The gate allows
1 to 240 characters, so the program refuses to write anything longer
and refuses anything that is not exactly one sentence.
"""

import os
import sys

REVIEW = (
    "The Moon serves dinner in silence \u2014 no air, no music, just Earth "
    "glowing through the window doing the atmosphere's job \u2014 yet the cheese, "
    "aged four billion years and faintly of dust, is the only dish that ever "
    "made me forgive the bill."
)


def main() -> int:
    text = REVIEW.strip()
    if not 1 <= len(text) <= 240:
        print(f"review is {len(text)} characters, must be 1-240", file=sys.stderr)
        return 1
    if text.count(".") != 1 or "?" in text or "!" in text:
        print("review must be exactly one sentence", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
