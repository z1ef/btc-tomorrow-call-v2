#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

Writes one Bitcoin price call for the Dec 8 (UTC) close to
$MAKEFUN_OUTPUT_DIR/entry.txt: a committed direction and price, one
catalyst with its mechanism, and an exact invalidation level, in two
sentences.

The call is computed from fresh market levels, not asserted bare.
Dec 7 closed near $47,200 after tagging $48,767, a +19% snap-back
from Saturday's $40,800 low. The rebound is a short squeeze, not
fresh spot demand: CoinGlass counted $366M of shorts liquidated in
24 hours (87% of liquidations in the last hour were shorts), funding
turned negative so shorts pay longs to stay short, and open interest
fell to $14.49B, its lowest since Dec 2024. The next magnet is the
short-liquidation cluster at $49,000. But Dec 7's ETF flow is not
published yet, so no spot inflow is confirmed, and the Fed decides
tomorrow (Dec 9, 25bp hike ~96% priced) -- traders will not chase
into that decision. So the close grinds halfway from here to the
cluster and stops: (47,850 + 49,000) / 2 = 48,425, rounded to $48,400.
The call dies if BTC closes below the $46,390 weekly close, rounded
to $46,400.

Deterministic by construction: a pure function of the constants
below. No clock, no randomness, no network, no environment-dependent
branch (only the output directory is read from the environment, as
the harness sets it). Two runs produce byte-identical entry.txt.
"""

import os

# Market levels, Dec 7-8 2026 (CoinGlass / Binance / CoinDesk /
# Farside, via public reporting; prices in USD).
CURRENT_PRICE = 47850       # BTC/USD, CoinGlass, Dec 8 07:35 CST
DEC7_HIGH = 48767           # BTC intraday high, Dec 7 (Binance)
DEC7_CLOSE = 47185          # BTC close, Dec 7 (Binance)
SATURDAY_LOW = 40800        # flash-crash low, Dec 5-6 weekend
CLUSTER = 49000             # nearby short-liquidation cluster
SHORT_LIQ_24H_M = 366       # shorts liquidated in 24h, Dec 7 ($M, CoinGlass)
WEEKLY_CLOSE = 46390        # BTC weekly close, Dec 7 (Bitstamp)

# The chain: squeeze grinds halfway from the current price to the
# $49,000 cluster, capped by pre-Fed caution (Dec 9 decision, 25bp
# hike ~96% priced; Dec 7 ETF flow unpublished, so no spot inflow
# confirmed yet). The midpoint is rounded to the nearest $100 so the
# call reads as a level, not a false-precision quote.
CALL_PRICE = round(((CURRENT_PRICE + CLUSTER) / 2) / 100) * 100  # 48,400
INVALIDATION = round(WEEKLY_CLOSE / 100) * 100                  # 46,400

ENTRY = (
    f"Bitcoin closes Dec 8 at ${CALL_PRICE:,}: the short squeeze grinds "
    f"price halfway to the ${CLUSTER:,} liquidation cluster \u2014 "
    f"${SHORT_LIQ_24H_M}M of shorts liquidated in 24 hours and funding "
    "negative, so shorts pay to stay short \u2014 while traders refuse "
    "to chase into tomorrow's Fed decision. Wrong if BTC closes below "
    f"${INVALIDATION:,}."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
