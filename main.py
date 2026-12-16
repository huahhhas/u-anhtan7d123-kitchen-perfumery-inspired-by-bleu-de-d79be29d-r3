"""Kitchen Bleu: a 30 g home perfume inspired by Bleu de Chanel."""

import os

ENTRY = """Kitchen Bleu, 30.0 g at 20%, inspired by Bleu de Chanel
Top: lemon 1.2 g, mint 0.6 g. Heart: grapefruit 1.2 g, ginger 0.6 g.
Base: cedarwood 1.2 g, sandalwood 0.9 g, incense 0.3 g. Oils total 6.0 g.
Add 24.0 g perfumer's alcohol; 6.0 + 24.0 = 30.0 g in all.
1) In a clean glass bottle add base, heart, then top; swirl 30 seconds.
2) Pour in alcohol, cap and shake 1 minute until clear.
3) Macerate 14 days in a dark, cool cupboard; shake gently daily for a week.
Cloudy? Rest 3 more days, then decant into a spray bottle.
Two sprays: fresh citrus-mint, warm spiced grapefruit, then dry cedar,
soft sandalwood and a whisper of incense that lasts.
Safety: patch-test 1 drop inside the elbow, wait 24 hours; skip if red
or itchy. Keep from eyes, flame and broken skin."""


def write_entry():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    write_entry()
