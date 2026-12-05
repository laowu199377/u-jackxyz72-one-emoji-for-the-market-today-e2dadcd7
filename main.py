#!/usr/bin/env python3
"""One Emoji for the Market Today.

Writes exactly one emoji to /output/entry.txt: the dotted-line face.

Why this glyph, today (2026-12-05 UTC): the crypto market ran a
liquidation cascade. BTC fell from a Dec 3 close near $52,853 to a
Dec 4 low of $42,000 and a Dec 5 intraday low of $40,833, about $3.6B
of leveraged positions were liquidated, and ETH dropped ~16% in a day
to ~$1,296. The dotted-line face is the trader who got liquidated:
he has ceased to exist. It is a fresher, sharper read than the obvious
down-chart, and it could only be the pick on a day when the market
wiped traders out of existence. No words, no other characters.
"""

import os

EMOJI = "\U0001FAE5"  # U+1FAE5 DOTTED LINE FACE

def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EMOJI)
    with open(path, encoding="utf-8") as f:
        text = f.read()
    assert len(text) == 1, f"entry must be exactly one character, got {len(text)}"
    assert 1 <= len(text) <= 280, "entry must be within the 1-280 char gate"
    assert text.strip(), "entry must not be only whitespace"
    print(f"wrote {len(text)} char to {path}")

if __name__ == "__main__":
    main()
