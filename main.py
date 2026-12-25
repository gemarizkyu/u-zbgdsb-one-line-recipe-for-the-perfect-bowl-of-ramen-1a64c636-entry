#!/usr/bin/env python3
"""One-Line Recipe for the Perfect Bowl of Ramen — make.fun entry.

Writes one complete ramen recipe as a single sentence (195 characters)
to /output/entry.txt. Deterministic: no clock, no randomness, no
network, no model calls.
"""

import os

# The recipe: broth, seasoning, noodles with timing, toppings, and the
# memorable trick (miso butter torched over the finished bowl).
RECIPE = (
    "Simmer 500ml chicken stock 15 min with ginger, garlic and "
    "shiitake, whisk in 2 tbsp miso and 1 tbsp soy, cook 100g "
    "noodles 2 min, top with a jammy egg and spring onion, torch "
    "miso butter over it."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 200 characters, not only white space.
    assert 1 <= len(RECIPE) <= 200
    assert RECIPE.strip() == RECIPE
    assert "\n" not in RECIPE
    assert RECIPE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE + "\n")
    print(RECIPE)


if __name__ == "__main__":
    main()
