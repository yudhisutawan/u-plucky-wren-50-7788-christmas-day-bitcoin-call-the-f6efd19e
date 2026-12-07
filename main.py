"""Christmas Day Bitcoin Call entry.

Writes a short, evidence-dense Bitcoin outlook (1-800 chars) ending in a
single Christmas Day 2026 price call with range and confidence, to
/output/entry.txt. Standard library only; writes nothing into the repo.
"""

import os

ENTRY = (
    "Bitcoin trades near $47,500 on Dec 7 after plunging to $40,953, its "
    "lowest since Jan 2024: down 22% in a week, the worst since June 2022, "
    "and 47% below the $126,021 Oct 6 ATH. Cross-currents collide into "
    "Christmas. Leverage is flushed: open interest is $14.49B, the lowest "
    "since Dec 2024, and the bounce came on $47B of volume. But spot ETF "
    "demand is still draining, -$1.4B in Dec after a record -$6.2B in Nov, "
    "IBIT -$1.1B. Reuters ties part of the slide to fears AI advances could "
    "threaten encryption, a story that fades without fresh evidence. "
    "With neither side dominant, expect a grind, not a trend. "
    "Christmas Day 2026 call: $50,000, range $45,000-$55,000. Confidence: "
    "65%. Wrong if: a daily close below $41,000, or ETF outflows above "
    "$500M in a single day."
)


def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= 800, "entry must be 1-800 chars, got %d" % len(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
