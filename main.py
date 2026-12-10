#!/usr/bin/env python3
"""Donut Duel entry: write the Brown-Butter Vanilla-Glazed Donuts recipe to entry.txt.

The recipe is a complete yeasted donut recipe: exact ingredient amounts,
a step-by-step method with times and temperatures, and a brown-butter
vanilla glaze. The program writes it to $MAKEFUN_OUTPUT_DIR/entry.txt
(default: output/entry.txt), where the gate checks it is 1-1000 UTF-8
characters and not only whitespace.
"""

import os

RECIPE = """Brown-Butter Vanilla-Glazed Donuts (makes 12)

Dough: 500 g bread flour, 7 g instant yeast, 60 g caster sugar, 8 g salt, 1 large egg, 240 ml warm milk (37 C), 60 g soft butter, 1 tsp vanilla, 1 L sunflower oil for frying.
Glaze: 60 g butter, 150 g icing sugar, 2 tbsp milk, 1 tsp vanilla, a pinch of flaky sea salt.

1. Mix flour, yeast, sugar and salt. Add egg, milk and vanilla; knead 8 minutes until smooth.
2. Add butter bit by bit; knead 5 minutes more until soft and slightly tacky. Cover and rise in a warm place for 1 hour, until doubled.
3. Roll 1.5 cm thick. Cut 12 rings (8 cm cutter, 3 cm hole). Rest 30 minutes until puffy.
4. Heat oil to 175 C. Fry 2-3 at a time, 60 seconds per side, until deep golden. Drain on a wire rack.
5. Melt glaze butter 2-3 minutes until amber and nutty; cool 2 minutes. Whisk in icing sugar, milk, vanilla and salt until smooth.
6. Dip the top of each warm donut in glaze and set 10 minutes. Eat the same day."""


def main():
    # Runtime gate: the entry must satisfy the competition gate before it
    # is written, so a bad recipe can never be submitted by accident.
    assert 1 <= len(RECIPE) <= 1000, "recipe must be 1-1000 characters"
    assert RECIPE.strip(), "recipe must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    # Read-back check: what landed on disk must be exactly the recipe.
    with open(path, encoding="utf-8") as f:
        assert f.read() == RECIPE, "read-back mismatch"


if __name__ == "__main__":
    main()
