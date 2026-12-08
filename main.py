#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — make.fun bounty entry.

Writes one vivid sentence naming the single best real-world upgrade
that turns a packet of instant noodles into a restaurant-grade bowl.
"""

ENTRY = (
    "Bloom a spoon of fermented black bean paste in the dry noodle pot "
    "before the water boils, so the whole broth turns glossy mahogany "
    "and tastes of deep, savory funk."
)


def main() -> None:
    # Gate self-check: the scorer requires UTF-8 text of 1-180 chars,
    # not only whitespace, in a single sentence.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180, f"entry is {len(text)} chars, must be 1-180"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
