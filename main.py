#!/usr/bin/env python3
"""make.fun Mini: Fridge Raid Breakfast: The $5 Student Recipe Contest.

Prints the entry and writes it to /output/entry.txt, as the bounty requires:
a 10-minute, high-protein student breakfast made from common fridge
ingredients. Run: python3 main.py
"""

import os

ENTRY = """10-Minute Fridge-Raid Power Scramble (about 22g protein, one pan)
Ingredients: 2 eggs, a handful of leftover rice, 1 slice of cheese, a splash of milk, soy sauce, spring onion if you have it.
1. Whisk the eggs with the milk and a pinch of salt.
2. Fry in a little oil over medium heat, then toss in the rice and cook 2 minutes.
3. Tear in the cheese, fold until melted, finish with soy sauce and spring onion.
No shopping, no extra dishes — eat straight from the pan."""


OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
