#!/usr/bin/env python3
"""Fridge Raid Breakfast entry: writes the winning recipe to /output/entry.txt.

The recipe is a fixed string: the winner of a 12-candidate blind tournament
plus an 8-candidate second batch, calibrated against the One Pack and Donut
Duel winners (see build-log.md). The program is fully deterministic: no
randomness, no clock, no network, no environment reads. It writes exactly
838 characters, no trailing newline.
"""

import os

RECIPE = """The 90-Second Steam-Fry Egg & Spinach Toast
Steam-fry: 1 tbsp water under the lid sets the whites in 90 seconds while the yolks stay liquid gold.
2 eggs, 60g frozen spinach, 1 tbsp oil, 2 slices bread (80g), 20g feta, 1 tbsp water, 1/4 tsp chilli flakes, salt.
1. Heat 1 tbsp oil on medium, fry 60g spinach 2 min until the water is gone and it darkens.
2. Make 2 gaps, crack in 2 eggs, salt, splash in 1 tbsp water, lid on fast.
3. Low heat 90 seconds: whites set, yolks stay runny, spinach steams underneath.
4. Toast 2 slices bread 1 min a side in the same pan, pile spinach and eggs on top.
5. Crumble 20g feta and 1/4 tsp chilli flakes over; cut the yolk and let it run.
Protein: ~20g per serving. Two toppers: 1 tbsp yogurt with lemon zest, or 20g cheddar melted under the lid 30 seconds. Tip: lid on fast, the steam cooks the white."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
