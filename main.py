#!/usr/bin/env python3
"""One-Line Memecoin Pitch entry for make.fun.

Writes a single invented memecoin pitch to entry.txt.

The coin is $SOCK: a made-up memecoin backed by the socks that
disappear in the dryer. The pitch is delivered with a straight face,
in the language of a real token pitch (deflationary supply, burn,
whitepaper), while the underlying asset is an absurd household
mystery everyone recognises.
"""

import os

ENTRY = (
    "$SOCK is a deflationary asset backed by lost dryer socks: "
    "every wash cycle burns supply, and the whitepaper is just "
    "the dryer's manual."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
