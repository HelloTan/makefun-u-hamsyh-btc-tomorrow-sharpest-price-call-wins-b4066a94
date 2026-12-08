#!/usr/bin/env python3
"""BTC Tomorrow call generator.

Writes one deterministic two-sentence BTC call for 9 December 2026 to
/output/entry.txt. No network, no randomness, no clock reads: every run
produces byte-identical output.

Thesis (researched 8 Dec 2026, ~21:35 WIB): BTC ~$47,600, rebounding from
the $40,844 crash low after a ~23% weekly drop. The Fed announces its
December decision on 9 Dec at 14:00 ET; a 25bp hike to 4.00-4.25% is ~93%
priced in, so the live risk is the dot plot, not the hike itself. A hike
with no hawkish surprise lets oversold dip-buyers push through the first
resistance at $48,300 toward the $50,000 psychological level. The call dies
on a daily close below $46,000, just under the 24h low, which would break
the recovery structure and reopen the crash low.
"""

import os

ENTRY = (
    # Gate: /output/entry.txt must be UTF-8, 1-400 chars, not only whitespace.
    # This call is 309 chars, two sentences: direction + catalyst, then the
    # exact invalidation level. Keep it that way on any future edit.
    "Bitcoin pushes through $48,300 toward $50,000 tomorrow as the Fed delivers "
    "its widely expected 25bp hike with no hawkish surprise in the dot plot, "
    "letting oversold dip-buyers extend the rebound from $40,800. "
    "Call dead if BTC closes below $46,000 \u2014 that breaks the recovery "
    "structure and reopens the crash low."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
