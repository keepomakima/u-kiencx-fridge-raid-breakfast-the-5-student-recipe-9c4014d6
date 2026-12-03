"""make.fun entry: Fridge Raid Breakfast — Golden Fridge Oat Cake.

Writes one recipe to /output/entry.txt: a 10-minute, high-protein breakfast
a student can cook from a basic fridge. Stdlib-only (os, sys); no network;
deterministic.

Design (from the published judge brief, criteria in order):
1. On-topic first: a 10-minute, high-protein breakfast from listed staples
   (eggs, oats, yogurt, frozen veg) — oats as the foundation, not a garnish;
   protein figure stated up front (~32 g).
2. Sounds tasty: a coherent salty-tangy-spicy system (cheddar + cold Greek
   yogurt + hot sauce + smoked paprika), peas turning bright green, and a
   sensory finish — crisp outside, soft and cheesy inside.
3. Practical: cheap ingredients that keep in a basic fridge, one small pan
   and a hob, steps a tired student can follow — including a no-flip
   lid-on alternative, so the risky step cannot ruin the dish.
4. Written so it can be cooked: amounts for every ingredient, numbered
   steps in the order they happen with times and heat, a doneness cue
   ("until the top no longer wobbles"), and an honest rough protein
   figure per serving.
5. Catchy name: "Golden Fridge Oat Cake" — the dish is a golden cake
   made from the fridge, and the name says exactly that.
"""

import os
import sys

TEXT = "Golden Fridge Oat Cake \u2014 egg, cheddar & yogurt. Serves 1 (10 min, 1 pan, \u224832 g protein)\n\n2 eggs\n40 g rolled oats\n100 g Greek yogurt \u2014 half in the batter, half to serve\n30 g mature cheddar, grated\n50 g frozen peas\n1 tsp butter\nSalt, pepper, a pinch of smoked paprika, 1 tsp hot sauce\n\n1. Whisk the eggs with half the yogurt, the oats, cheddar, a pinch of paprika, salt and pepper; rest 1 min while a small pan heats over medium heat.\n2. Melt the butter; tip in the peas and fry 1 min until they turn bright green.\n3. Pour in the batter and press flat with a spatula.\n4. Cook 3 min until the base is golden and the edges set, then flip in one confident move; 2 min more, until the top no longer wobbles.\n5. Slide onto a plate, dollop the rest of the yogurt on top and spoon the hot sauce over. Cut it like a cake \u2014 crisp outside, soft and cheesy inside, the cold yogurt cutting through the heat.\nSkip the flip: lid on, low heat, 3 min more \u2014 it sets right through."

OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"
ENTRY_PATH = os.path.join(OUTPUT_DIR, ENTRY_FILENAME)


def validate_entry(text: str) -> int:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 1000 characters,
    # counted as Unicode code points, and not only white space.
    if not (1 <= len(text) <= 1000):
        print(f"entry length {len(text)} outside 1-1000", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only white space", file=sys.stderr)
        return 1
    return 0


def write_entry() -> None:
    """Write the validated entry text to /output/entry.txt (UTF-8, LF)."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(ENTRY_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


def main() -> int:
    if validate_entry(TEXT) != 0:
        return 1
    write_entry()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
