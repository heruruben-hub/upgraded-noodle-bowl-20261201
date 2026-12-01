#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes one complete upgraded instant-noodle recipe (single pack) to
/output/entry.txt. The recipe text is written here in this session.
"""

import os

RECIPE = """Midnight Miso Butter Ramen — one pack, upgraded.

BROTH: 1 tbsp white miso, 1 tsp soy sauce, 1 tsp sesame oil, 1/2 tsp sugar, 1 tsp chilli crisp, 1 tsp lime.
PROTEIN: 2 rashers bacon, chopped.
VEG: 1 spring onion, sliced; 30g baby spinach.
EGG: 1 egg.
TOPPINGS: 1 tsp sesame seeds, extra chilli crisp, spring onion.

1. Boil 400ml water on high. Add noodles and sachet; cook 2 min, stirring.
2. Dissolve miso in a spoonful of hot broth, stir back in with the bacon; simmer on medium 1 min.
3. Crack in the egg, lid on, low heat 2 min for a jammy yolk.
4. Off heat, stir in spinach 30 sec until just wilted.
5. Serve in a bowl; top with sesame, chilli crisp, spring onion.

VARIATIONS: (1) Veggie: bacon → 60g mushrooms + 1 tsp peanut butter. (2) Spicy Korean: miso → 1 tbsp gochujang + extra lime.

TIPS: (1) Cook noodles 30 sec under packet time so they stay springy, not soggy. (2) Dissolve miso off the boil to keep its sweet depth. (3) Taste first: rich, but still tasting of noodles, not salt.
"""


def main() -> None:
    text = RECIPE
    assert 1 <= len(text) <= 1000, f"recipe is {len(text)} chars, must be 1-1000"
    assert text.strip(), "recipe must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
