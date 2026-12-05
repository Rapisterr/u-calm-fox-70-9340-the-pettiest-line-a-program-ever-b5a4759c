#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered — make.fun entry.

Writes one line (97 characters) to $MAKEFUN_OUTPUT_DIR/entry.txt:
the pettiest thing a piece of software has ever done to a person.
Stdlib only. Exits 0.
"""

import os

LINE = "Autocorrect changed my coworker's name to 'Meth' and only asked if I meant that after I hit send."


def main():
    # The gate only ever judges 1-140 characters; refuse to write anything else.
    if not 1 <= len(LINE) <= 140:
        raise SystemExit(f"line is {len(LINE)} characters, outside the 1-140 gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
