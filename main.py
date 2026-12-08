#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes one bold, specific, checkable prediction for crypto and AI in
2027 to /output/entry.txt.

The prediction: by December 2027 a single AI agent will outspend any
single human wallet in USDC, paying for its own compute, data and APIs
on-chain. Grounded in verified 2025-2026 trends:

- Stablecoins settled ~$33T in 2025, surpassing Visa (~$16.7T)
  (Binance Research / Artemis).
- Coinbase's x402 (May 2025) lets agents pay per API call in USDC:
  235,515,384 cumulative payments worth $56.37M (9 May 2025–25 Oct
  2026), ~3.1M payments in the 30 days to late Oct 2026. Agents
  cannot open bank accounts or hold cards, so programmable dollars
  are their native money.
- The US GENIUS Act (July 2025) gave stablecoins a federal legal
  foundation, letting builders commit real products to these rails.

The line is deterministic: the same bytes on every run, no network,
no randomness, no input files.
"""

import os

LINE = (
    "By December 2027, an AI agent will outspend any single human "
    "wallet in USDC, paying for its own compute, data and APIs on-chain."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
