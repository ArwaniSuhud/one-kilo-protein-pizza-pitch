#!/usr/bin/env python3
"""Write one short pitch for the 1 kg high-protein pizza to /output/entry.txt.

Deterministic: no randomness, no clock, no network. The pitch is a fixed
string, so every run writes byte-identical output.
"""

import os

PITCH = (
    "One kilo of pizza, 120 grams of protein \u2014 and it still tastes like "
    "pizza night. Start with a crust of 300 g Greek yoghurt and 300 g "
    "self-raising flour, rolled thin and brushed with olive oil. Spread "
    "200 g tomato passata, then 250 g part-skim mozzarella and 150 g "
    "shredded chicken breast, finished with cherry tomatoes and basil. "
    "Bake 12 minutes in a hot home oven at 240\u00b0C until the cheese "
    "bubbles and the base crisps. That is a whole kilo on the tray, about "
    "120 g of protein, roughly 30 g a slice \u2014 real food, no powder, no "
    "compromise. Slice it into four and eat the whole kilo without the "
    "guilt."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
