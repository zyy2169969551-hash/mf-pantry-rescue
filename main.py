"""Midnight Pantry Rescue Recipe Cards — entry for make.fun.

Writes the entry to output/entry.txt and prints it.
"""

import os

ENTRY = """Midnight Garlic-Chili Noodles (serves 1, 10 minutes)
Ingredients: 80g spaghetti; 2 tbsp olive oil; 3 garlic cloves, sliced; 1 tsp chili flakes; 1 tbsp soy sauce; 1 tsp honey; 1 tbsp peanut butter; 60ml hot pasta water; 1 tsp rice vinegar; black pepper.
Method:
1. Boil spaghetti in well-salted water until 1 minute shy of done; reserve pasta water.
2. Meanwhile warm oil on low, add garlic and chili, and cook 2 minutes until pale gold, never brown.
3. Whisk soy, honey, peanut butter, vinegar, and pasta water into a glossy sauce.
4. Drain noodles into the pan, pour in sauce, toss 1 minute over medium heat until it clings.
Pro tip: finish with a fried egg or frozen peas straight from the freezer; the hot noodles thaw them while you toss."""


def main() -> None:
    os.makedirs("output", exist_ok=True)
    with open("output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
