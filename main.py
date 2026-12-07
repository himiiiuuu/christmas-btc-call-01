#!/usr/bin/env python3
"""Christmas Day Bitcoin Call entry.

Writes a single short English Bitcoin outlook ending in one Christmas Day
2026 price call to /output/entry.txt. Deterministic: no network, no clock,
no randomness; the same bytes on every run.
"""

import os

ENTRY = (
    "Bitcoin trades near $47,100 on 7 December after a brutal week: -21% in "
    "seven days, -38% in thirty, after a weekend slide to $40,953, lowest "
    "since January 2024, then a 6-8% bounce. The trigger: fear fast AI "
    "progress could one day break today's encryption, sending money to "
    "safe havens. That fear is paused, not answered: the 24-hour range, "
    "$43,400-$47,495, shows buyers near $43,000, none above $47,500. "
    "Into Christmas, three drivers decide it: ETF flows turning from "
    "selling to buying, funding rates staying calm, and whether the "
    "encryption scare fades or flares again. The April 2024 halving caps "
    "new supply at 450 BTC a day. Call: Bitcoin closes Christmas Day at "
    "$44,000, range $38,000-$52,000, confidence 55%. Wrong if ETF outflows "
    "persist next week or BTC loses $40,000, then $35,000 comes fast."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
