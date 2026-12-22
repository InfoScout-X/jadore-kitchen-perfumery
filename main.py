"""Kitchen Perfumery: An Inspired-by J'adore Recipe.

Gate: /output/entry.txt, UTF-8, 1-900 characters.
"""

import os

ENTRY = (
    "J'adore-inspired, 30 g kitchen batch. Use skin-safe fragrance oils only, never raw essential oils undiluted, in perfumer's alcohol.\n"
    "Weigh base first: musk 0.6 g, vanilla 0.6 g, cedar 0.5 g, blackberry 0.4 g. Add heart: jasmine 0.6 g, lily-of-the-valley 0.4 g, tuberose 0.4 g, freesia 0.3 g, rose 0.4 g, orchid 0.3 g, plum 0.3 g, violet 0.2 g. Add top: pear 0.4 g, melon 0.3 g, magnolia 0.3 g, peach 0.3 g, mandarin 0.3 g, bergamot 0.4 g. Top up with perfumer's alcohol 23.0 g in a glass bottle.\n"
    "Cap, swirl gently (never shake hard or heat), label with the date, and macerate cool and dark 4 weeks, swirling daily the first week; then decant to a spray bottle and rest 48 hours. If any supplier skin-safe limit is lower, follow the supplier.\n"
    "Patch test inside the elbow for 24 hours; do not use if red, itchy or burning. Keep from eyes, broken skin, children and flames."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 900
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

# Creative note: all eighteen public notes are weighed, grouped
# base-heart-top so a beginner mixes in the right order. Safety
# wording mirrors the verified kitchen-perfumery pattern: skin-safe
# oils only, supplier limits win, maceration, patch test, warnings.
