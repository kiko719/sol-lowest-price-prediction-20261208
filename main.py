#!/usr/bin/env python3
"""One-line entry for the make.fun bounty
u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.

The entry is a single line: one predicted lowest SOL price in USD for
the next 24 hours, plus a few words on why. The program prints the line
and writes it to the grader's output folder as entry.txt, the file this
bounty judges by.

The call, grounded in live CoinGecko data checked 2026-12-08 ~21:30 WIB:
SOL ~$59.79, 24h range $58.98-$62.80, down -17.4% on the week
($72.41 -> $59.79), while BTC bounced +2.4% to $47,522 in the same 24h.
SOL is lagging the BTC bounce with weekly momentum still down, so the
call is a break under the $55 psychological level flushing longs into
a liquidation cascade, landing at $54.87. Distinct from the other Muse
angles in this bounty: not a $56.49 support-shelf retest (Luis) and not
a $58.41 wick sweep (Mola).

Standard library only; deterministic; exits 0.
"""

import os

LINE = (
    "SOL lowest $54.87 \u2014 SOL trails BTC's +2.4% bounce after a "
    "-17.4% week; a break under $55 flushes longs in a liquidation cascade."
)

# The gate requires 1 to 180 UTF-8 characters, not only whitespace.
MAX_CHARS = 180


def main():
    line = LINE.strip()
    assert 1 <= len(line) <= MAX_CHARS, f"line is {len(line)} chars"
    assert line, "line must not be blank"
    print(line)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        pass
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
