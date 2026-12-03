#!/usr/bin/env python3
"""One Pan, One Perfect Omelette.

Writes one complete omelette recipe as plain text to /output/entry.txt.
Deterministic, standard library only, no network, no input files.
"""

import os

RECIPE = """THE ONE-PAN PERFECT OMELETTE (serves 1)

INGREDIENTS
- 3 large eggs, 1 tbsp cold water, 1/4 tsp salt, pinch of pepper
- 1 tbsp unsalted butter
- Filling: 30 g Gruyere, 1 tbsp chives, 2 tbsp diced ham

METHOD
1. Whisk eggs, water, salt and pepper 20 seconds, just blended and frothy.
2. Melt butter in a 20 cm pan over medium heat, 1 minute, until foaming.
3. Pour in eggs. Stir gently 20 seconds, then leave to set 30 seconds.
4. When the top is just wet, scatter filling over one half. Cook 20 seconds more.
5. Tilt pan, fold the empty half over, slide onto a warm plate. Serve at once.

VARIATIONS
- Mushroom & thyme: swap ham for 4 sliced mushrooms, sauteed 2 minutes in the butter first.
- Smoked salmon & dill: 30 g salmon and dill instead of ham, plus lemon.

TIPS
- Cold water in the eggs makes steam that keeps the omelette fluffy.
- Pull it off while the top still looks wet; it finishes on the plate.
- Never cook past golden: high heat or extra minutes turn eggs rubbery.
"""


def main() -> None:
    text = RECIPE.strip() + "\n"
    assert 1 <= len(text) <= 1000, f"recipe is {len(text)} chars, must be 1-1000"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
