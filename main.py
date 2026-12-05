#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December — make.fun entry.

Writes one exact Bitcoin price call plus one sentence of concrete
reasoning to /output/entry.txt, per the competition gate:
UTF-8 text, 1-240 characters, not only whitespace.
"""

import hashlib
import os
import sys

# The entry text: one exact price (Binance BTC/USDT daily close, 7 Dec 2026)
# plus one sentence of reasoning. $45,271 is the 23.6% Fibonacci
# retracement of the Dec 3 high $59,639.82 -> Dec 5 low $40,832.87 flush
# ($40,832.87 + 0.236 x $18,806.95 = $45,271.31), with the $3.8B
# liquidation cascade exhausting sellers and short covering lifting
# the bounce. Fix round (lesson #49): the v1 sentence also anchored on
# the Dec 4 $45,500 close as "resistance" — a dead anchor, since Dec 5
# already traded a $48,895.28 high, $3,395 above it — and "stalls" was a
# bearish verb for a bullish call. The retracement is now the ONLY
# explanation for the number.
LINE = (
    "$45,271: the 23.6% retracement of the $59,639.82-to-$40,832.87 "
    "flush, as the $3.8B liquidation cascade exhausts sellers and "
    "short covering lifts the bounce."
)


def main() -> int:
    if not LINE or not LINE.strip():
        print("gate: FAIL — entry is empty or whitespace only", file=sys.stderr)
        return 1
    if len(LINE) > 240:
        print(f"gate: FAIL — {len(LINE)} chars exceeds 240", file=sys.stderr)
        return 1
    raw = LINE.encode("utf-8")
    if len(raw) > 240:
        print(f"gate: FAIL — {len(raw)} bytes exceeds 240", file=sys.stderr)
        return 1

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

    # Self-check: what landed on disk must be the entry text, byte for byte.
    with open("/output/entry.txt", "rb") as f:
        written = f.read()
    if written != raw:
        print("gate: FAIL — /output/entry.txt differs from the entry text",
              file=sys.stderr)
        return 1

    print(f"wrote /output/entry.txt")
    print(f"chars: {len(LINE)} (limit 240)")
    print(f"bytes: {len(raw)} (limit 240)")
    print(f"sha256: {hashlib.sha256(raw).hexdigest()}")
    print("gate: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
