import os

ENTRY = "Bleu Kitchen Perfume — 30.0 g, 20% perfume\nTop: lemon 1.2 g, mint 0.6 g. Heart: grapefruit 1.2 g, ginger 0.6 g. Base: cedarwood 1.2 g, sandalwood 0.9 g, incense 0.3 g. Oils = 6.0 g; add 24.0 g perfumer's alcohol = 30.0 g.\n1. In a clean glass bottle add base, then heart, then top; swirl 30 seconds.\n2. Add alcohol, cap, shake 1 minute until clear.\n3. Macerate 14 days in a dark, cool cupboard, shaking gently daily for 7 days. If cloudy, rest 3 more days; then decant to a spray bottle.\nWear 2 sprays: bright citrus-mint, warm ginger, then dry cedar, soft sandalwood and a whisper of incense.\nSafety: patch-test 1 drop on inner elbow for 24 hours; skip if red or itchy. Keep from eyes, flame and broken skin."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
