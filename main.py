"""Write a three-ingredient 2 AM snack recipe to /output/entry.txt.

The recipe is built for the contest judge's order of priorities: exactly
three plausible late-night ingredients first, then craving, speed, and
almost no cleanup. Spicy instant ramen brings the heat and salt, a runny
egg yolk and a slice of American cheese melt into a glossy sauce, and the
whole thing is eaten from the cooking pot in about four minutes.
"""

import os

MAX_CHARS = 600

INGREDIENTS = [
    "1 pack spicy instant ramen with its seasoning",
    "1 egg",
    "1 slice American cheese",
]

ENTRY = """Cheesy Egg Ramen, Eaten From the Pot
Exactly 3 ingredients: 1 pack spicy instant ramen with its seasoning, 1 egg, 1 slice American cheese.
1. Boil the noodles in a small pot for 2 minutes; drain all but 1/4 cup of the water.
2. Stir in the seasoning, crack the egg on top, cover for 1 minute until the white sets and the yolk stays runny.
3. Lay the cheese over everything, cover 30 seconds to melt, then stir once so yolk and cheese turn the broth into a glossy, spicy sauce.
Eat straight from the pot: hot, salty, creamy and slurpy, done in 4 minutes, one pot to rinse."""


REQUIRED_AMOUNTS = ("1 pack", "1 egg", "1 slice", "1/4 cup")
REQUIRED_TIMINGS = ("2 minutes", "1 minute", "30 seconds", "4 minutes")
REQUIRED_STEPS = ("1. ", "2. ", "3. ")


def validate(text):
    """Check caps, exactly 3 ingredients, amounts, timings and steps."""
    if not isinstance(text, str):
        return False
    if not 1 <= len(text) <= MAX_CHARS:
        return False
    if not text.strip():
        return False
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False
    if len(INGREDIENTS) != 3:
        return False
    lowered = text.lower()
    for ingredient in INGREDIENTS:
        # Each named ingredient must actually appear in the recipe text.
        key = ingredient.split(" ", 2)[-1].lower()
        if key not in lowered:
            return False
    if "exactly 3 ingredients" not in lowered:
        return False
    # A usable 2 AM recipe must state its amounts, not just name foods.
    for amount in REQUIRED_AMOUNTS:
        if amount not in lowered:
            return False
    # Timings prove the speed claim and stop steps drifting into vagueness.
    for timing in REQUIRED_TIMINGS:
        if timing not in lowered:
            return False
    # Three numbered steps keep the method scannable half-asleep.
    for step in REQUIRED_STEPS:
        if step not in text:
            return False
    return True


def main():
    assert validate(ENTRY), "entry failed validation"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
