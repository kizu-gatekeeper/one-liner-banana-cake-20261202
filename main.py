"""Write one classic five-pound banana cake recipe.

The recipe: one pound (454 g) each of flour, butter, sugar, eggs and
very ripe bananas, creamed and folded in a clear order, baked in a lined
9-inch tin at 170 C until a skewer comes out clean. It closes with two
genuinely different variations (chocolate-peanut butter, walnut
streusel) and three fail-proof tips covering banana ripeness for
flavour, room-temperature ingredients and no overmixing for an even
rise, and a foil tent so the centre finishes moist.
"""

import os

RECIPE = (
    "Five-Pound Banana Cake: take 1 lb (454 g) each of plain flour, "
    "butter, caster sugar, eggs (about 8) and very ripe, "
    "black-spotted bananas. Heat the oven to 170\u00b0C/325\u00b0F and line a "
    "9-inch tin. Beat butter and sugar pale and fluffy, 4 minutes. "
    "Beat in the eggs one at a time with a spoonful of flour. Mash "
    "the bananas and stir in. Fold in the remaining flour with 2 tsp "
    "baking powder until just combined. Bake 55\u201365 minutes until deep "
    "gold and a skewer comes out clean; cool 15 minutes, "
    "then turn out. Tender buttery crumb, crackly top, warm caramel "
    "banana in every bite. Variations: 1) fold in 100 g dark chocolate "
    "chunks and swirl through 2 tbsp peanut butter; 2) add 100 g toasted "
    "walnuts under a brown-sugar cinnamon streusel. Tips: 1) bananas "
    "must be nearly black \u2014 under-ripe fruit bakes bland and dry; "
    "2) bring everything to room temperature and stop mixing once the "
    "flour vanishes, for an even rise with no tunnels; 3) tent with foil "
    "at 40 minutes if it browns fast, so the centre sets moist."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
