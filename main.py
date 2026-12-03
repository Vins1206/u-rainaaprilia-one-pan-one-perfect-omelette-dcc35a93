#!/usr/bin/env python3
"""One Pan, One Perfect Omelette — make.fun entry.

Writes one complete omelette recipe as plain text to /output/entry.txt:
exact amounts, step-by-step cooking with times and heat, two variation
ideas, and three tips for an omelette that stays fluffy and golden.
Pure Python 3 stdlib, no network, no input files.
"""

import os

RECIPE = """THE GOLDEN 90-SECOND OMELETTE

3 large eggs, 1 tbsp cold butter, 2 tbsp cream, 1/4 tsp salt, pinch white pepper, 30 g grated Gruyere, 1 tbsp snipped chives.

1. Whisk eggs, cream, salt and pepper 30 sec until uniform, no streaks.
2. Melt butter in a 20 cm non-stick pan on medium-low until foaming and nutty, 30 sec.
3. Pour in eggs. Stir slowly with a spatula 20 sec, then stop; let it set 20 sec.
4. Scatter Gruyere and chives on the half still shiny. Tilt pan, fold in thirds, 10 sec.
5. Slide onto a warm plate, seam down. Rest 30 sec; the centre finishes soft and creamy.

VARIATIONS: Smoky Spanish - 30 g Manchego instead of Gruyere, 2 tbsp diced chorizo, pinch smoked paprika. Green garden - basil and dill instead of chives, 30 g goat cheese, a little lemon zest.

TIPS: 1) Cold butter in the eggs keeps them tender. 2) Take the pan off the heat while the top still glistens - it sets on the plate, never rubbery. 3) Salt before whisking, never after, for a fluffy golden finish.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"wrote /output/entry.txt ({len(RECIPE)} characters)")


if __name__ == "__main__":
    main()
