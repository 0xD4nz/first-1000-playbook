#!/usr/bin/env python3
"""The First $1,000 Playbook entry.

Writes a short, concrete plan for making $1,000 in the first week with an
AI agent (talking-avatar promo videos for small shops) to /output/entry.txt.
"""

import os

# Day-by-day plan, kept as named parts so each beat can be checked alone.
HOOK = (
    "Sell 15-second talking-avatar promo videos to small food and coffee shops. "
    "START $0: free AI video, voice and caption tools. "
)
DAY_1 = "DAY 1: make 3 free sample videos for real local shops. "
DAY_2 = (
    "DAY 2: DM 100 shops a day on WhatsApp/Instagram with a sample: "
    "'$20 for a 3-video pack.' Expect 1 in 10 to reply, 1 in 4 replies to buy. "
)
DAYS_3_4 = (
    "DAYS 3-4: deliver fast (agent writes script, voice, captions; "
    "30 min/video), ask each buyer for 2 referrals, raise price to $30/pack. "
)
DAYS_5_7 = (
    "DAYS 5-7: keep DMing 100/day, referrals convert, "
    "list the pack on Fiverr at $19. "
)
MATH = (
    "MATH: 20 packs x $30 = $600, 10 Fiverr orders x $15 net = $150, "
    "5 buyers take a $50 monthly retainer = $250. Total $1,000. "
)
MONEY = (
    "MONEY: local shops pay 50% upfront by bank transfer/QRIS, balance on "
    "delivery; Fiverr pays out to bank in 2-3 days, minus its 20% fee "
    "($19 list price, $15 net). "
    "First action today: make sample video #1."
)

ENTRY = HOOK + DAY_1 + DAY_2 + DAYS_3_4 + DAYS_5_7 + MATH + MONEY


def main():
    # Gate: /output/entry.txt must be 1-900 UTF-8 chars.
    assert 1 <= len(ENTRY) <= 900, f"entry is {len(ENTRY)} chars, must be 1-900"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
