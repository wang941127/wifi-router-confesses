import os

LINE = "Confession: I reboot at 2:13 a.m. on purpose. Your fridge livestreams leftovers, your printer whispers firmware updates, and your smart bulb just joined to gossip — I blink green, but I never agreed to be their unpaid therapist."
MAX_CHARS = 280


def main() -> None:
    assert LINE and "\n" not in LINE and "\r" not in LINE, "entry must be exactly one line"
    assert len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, limit is {MAX_CHARS}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
