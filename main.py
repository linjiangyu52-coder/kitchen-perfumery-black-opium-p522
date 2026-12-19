#!/usr/bin/env python3
"""Kitchen Perfumery entry: writes one <=1000-character recipe text."""
import os

# 30.00 g total; fragrance materials sum to 4.20 g (14% scent load).
INGREDIENTS = [
    ("Perfumer's alcohol (or 190-proof ethanol)", 25.80),
    ("Black coffee CO2 extract", 0.90),
    ("Vanillin crystals", 0.60),
    ("Vanilla absolute", 0.30),
    ("Jasmine absolute", 0.60),
    ("Orange blossom absolute", 0.45),
    ("Pear accord (ethyl decadienoate, 10% in DPG)", 0.15),
    ("Pink pepper essential oil", 0.30),
    ("Patchouli essential oil", 0.45),
    ("Cedarwood essential oil", 0.45),
]

RECIPE = """Midnight Coffee-Vanilla (inspired by Black Opium), 30 g, ~14% scent
Weigh (0.01 g scale): perfumer's alcohol 25.80 g; black coffee CO2 extract 0.90 g; vanillin crystals 0.60 g; vanilla absolute 0.30 g; jasmine absolute 0.60 g; orange blossom absolute 0.45 g; pear accord (ethyl decadienoate 10% in DPG) 0.15 g; pink pepper oil 0.30 g; patchouli oil 0.45 g; cedarwood oil 0.45 g.
Steps: 1) Alcohol in a clean glass bottle; add vanillin, swirl in a warm (not hot) water bath till dissolved. 2) Add coffee, vanilla, patchouli, cedar; swirl. 3) Add jasmine, orange blossom, pear, pink pepper; cap, shake 1 minute. 4) Macerate 14 days in a dark cupboard, shaking gently daily the first week, then cure 7 days untouched. 5) If cloudy, coffee-filter into an amber spray bottle; label it.
Safety: patch-test one spray inside the elbow, wait 24 h; stop if red/itchy. Avoid broken skin and eyes; flammable, keep from flame and children. Obey each supplier's skin-use limit; home blend, not for sale."""


def validate() -> None:
    total = sum(grams for _, grams in INGREDIENTS)
    assert abs(total - 30.00) < 1e-9, total
    assert 1 <= len(RECIPE) <= 1000, len(RECIPE)
    for note in ("coffee", "vanilla", "jasmine", "orange blossom",
                 "pear", "pink pepper", "patchouli", "cedar"):
        assert note in RECIPE.lower(), note


def main() -> None:
    validate()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")
    print(f"wrote /output/entry.txt ({len(RECIPE)} characters)")


if __name__ == "__main__":
    main()
