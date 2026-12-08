#!/usr/bin/env python3
"""The Daily Solana Research Formula — make.fun bounty entry.

Deterministic, stdlib-only: writes the daily Solana research formula
to /output/entry.txt. No network access, no randomness. The formula is
a five-step daily loop — pull, score, decide, alert, log — with named
sources, named thresholds and explicit failure handling, so a research
desk could run it as-is.
"""

import os

ENTRY = (
    "DAILY SOLANA RESEARCH FORMULA - 06:00 UTC cron via GitHub Actions. "
    "1) PULL: Helius DAS txns, metadata, Birdeye price/volume, Solscan "
    "logs, Santiment social, Dune sol-dex-volume. 2) SCORE: GPT-4o-mini "
    "rates volume +50% 24h, pair age <6h, holders +10%, whales >$100k, "
    "z-score vs 30d baseline. 3) DECIDE: score >=7 + 2 signals = WATCH; "
    ">=9 or whale cluster >=3 = ACT. 4) ALERT: Telegram bot; ACT instant, "
    "WATCH in 08:00 digest; dedupe token+signal 6h, cap 5/day, mute <5. "
    "5) LOG: SQLite; retry 3x exponential backoff; Helius 429 = pause "
    "60s; missing feed = DATA GAP + skip; never act on stale data."
)


def main() -> None:
    # Gate: entry must be 1-600 chars of non-whitespace UTF-8 text.
    assert 1 <= len(ENTRY) <= 600, f"entry length {len(ENTRY)} outside gate"
    assert ENTRY.strip(), "entry is whitespace only"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    data = ENTRY.encode("utf-8")
    print(f"wrote {path}: {len(ENTRY)} chars, {len(data)} bytes")


if __name__ == "__main__":
    main()
