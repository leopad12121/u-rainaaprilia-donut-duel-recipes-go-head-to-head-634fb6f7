"""Write a brown-butter cardamom donut recipe to /output/entry.txt.

A classic yeasted ring donut on believable brioche ratios (500g bread
flour, 80g sugar, 10g instant yeast, 2 eggs, 240ml warm milk, 60g butter),
proved 60 minutes, cut into 8cm rings, rested 30 minutes and fried in
batches of 3 at 175°C, 70 seconds a side, then dipped in a brown-butter
glaze whisked while the butter is still warm. Cardamom in the dough makes
it distinctive without being gimmicky. Deterministic: the same recipe text
on every run.
"""

import os
from pathlib import Path

RECIPE = "Brown-Butter Cardamom Donuts (makes 12)\nDough: 500g bread flour, 80g sugar, 10g instant yeast, 8g fine salt, 1 tsp ground cardamom, 2 large eggs, 240ml warm milk (40\u00b0C), 60g soft butter.\nGlaze: 120g icing sugar, 40g brown butter (cooked 3 min until nutty), 2 tbsp milk, 1/2 tsp vanilla extract, pinch salt.\n1. Whisk flour, sugar, yeast, salt, cardamom. Add eggs and milk; knead 8 min until smooth. Knead in butter, 5 min more, until elastic.\n2. Cover; rise 60 min until doubled.\n3. Roll to 1.5cm thick. Cut 8cm rings with a 3cm hole. Rest on floured tray 30 min until puffy.\n4. Fry in batches of 3 in oil at 175\u00b0C, 70 sec per side, until deep gold. Drain on rack; cool 10 min.\n5. Whisk warm brown butter with icing sugar, milk, vanilla and salt until smooth. Dip tops; set 10 min."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
