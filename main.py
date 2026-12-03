#!/usr/bin/env python3
"""Bitcoin Prediction Price Tomorrow — make.fun entry.

Writes one short Bitcoin price forecast for the close of 6 December 2026
(the day after entries close) to /output/entry.txt.

The forecast is a fixed, deterministic text: no network, no randomness,
no clock reads. The program verifies the text against its pinned SHA-256
and exact byte count before writing it, so a changed output fails loudly
instead of submitting a different forecast.

Market grounding (3 Dec 2026, ~19:52 UTC, CoinGecko): BTC $51,447, -13.9%
in 24h, after closing 2 Dec near $59,633 — the flush the text reasons from.
"""

import hashlib
import os
import sys

# The forecast: 277 characters, 279 bytes (UTF-8), inside the 1-280 gate.
ENTRY_TEXT = (
    "Bitcoin closes Dec 6 at $54,700. Today's -14% flush to $51,400 washed "
    "out leverage after the $59,600 top, and buyers defended $51,000 while "
    "funding reset. The bounce retraces 40% of the $8,200 drop, stalling "
    "under broken $57,300 support. Wrong if $51,000 breaks \u2014 then $48,000."
)

# Pinned expected output, verified before the program writes anything.
EXPECTED_SHA256 = "148521e53cb6eedba1a2922ef78b09e9f28602a3dba6eda727e9b69a726bada6"
EXPECTED_BYTES = 279
EXPECTED_CHARS = 277


def main() -> int:
    data = ENTRY_TEXT.encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        print(f"byte count mismatch: got {len(data)}, want {EXPECTED_BYTES}",
              file=sys.stderr)
        return 1
    if len(ENTRY_TEXT) != EXPECTED_CHARS:
        print(f"char count mismatch: got {len(ENTRY_TEXT)}, want {EXPECTED_CHARS}",
              file=sys.stderr)
        return 1
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        print(f"sha256 mismatch: got {digest}, want {EXPECTED_SHA256}",
              file=sys.stderr)
        return 1
    if not 1 <= len(ENTRY_TEXT) <= 280 or not ENTRY_TEXT.strip():
        print("entry fails the 1-280 character gate", file=sys.stderr)
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as f:
        f.write(data)
    print(f"wrote {out_path}: {len(ENTRY_TEXT)} chars, "
          f"{len(data)} bytes, sha256 {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
