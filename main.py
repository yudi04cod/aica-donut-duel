#!/usr/bin/env python3
"""Donut Duel entry: writes a 1 kg high-protein donut recipe to /output/entry.txt.

Stdlib only, deterministic: the same text is written on every run.
"""

import os

RECIPE = (
    "GOLDEN PROTEIN DONUTS - 1 kg high-protein flour (makes 30)\n"
    "\n"
    "DOUGH: 1 kg high-protein flour, 14 g instant yeast, 120 g caster sugar, "
    "12 g fine salt, 3 eggs (150 g), 420 ml warm milk (40 C), "
    "90 g soft butter, 1 tsp vanilla.\n"
    "\n"
    "1. Mix flour, yeast, sugar, salt. Add eggs, milk, vanilla; knead 8 min "
    "until smooth. Add butter; knead 6 min more until elastic and it passes "
    "the windowpane test.\n"
    "2. Rest 10 min, shape 30 rings (60 g each). Proof 45-60 min at 28 C "
    "until doubled.\n"
    "3. Fry at 175 C, 60-75 seconds a side, until deep golden. Drain on a "
    "wire rack, not paper, so the crust stays crisp.\n"
    "\n"
    "TOPPINGS: (a) Vanilla glaze - 150 g icing sugar, 2 tbsp milk, "
    "1 tsp vanilla. (b) Chocolate protein glaze - 120 g dark chocolate, "
    "1 tbsp cocoa, 30 g whey, 2 tbsp warm milk.\n"
    "\n"
    "TIPS: (1) Keep oil at 175 C - cooler oil soaks in and makes donuts "
    "greasy. (2) Do not over-proof; a finger dent that springs back slowly "
    "means ready. (3) Glaze while just warm so it sets thin and shiny; eat "
    "within 6 hours.\n"
)


def main() -> None:
    # Validation step: the gate requires UTF-8 text of 1-1000 characters,
    # not only white space. Fail loudly instead of writing a bad entry.
    if not (1 <= len(RECIPE) <= 1000):
        raise SystemExit(f"recipe is {len(RECIPE)} characters, must be 1-1000")
    if not RECIPE.strip():
        raise SystemExit("recipe is only white space")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
