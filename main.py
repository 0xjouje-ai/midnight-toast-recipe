#!/usr/bin/env python3
"""Midnight Toast Recipe Contest entry.

Writes one short toast recipe to /output/entry.txt:
one slice of bread, at most four ordinary pantry ingredients,
steps a first-time cook can follow in minutes.
No network, no input, no dependencies -- stdlib only.
"""

import os

# Recipe design (why these choices):
# - Exactly four pantry staples: butter, honey, chilli flakes, flaky salt.
#   Brown butter gives nutty depth with no extra ingredient.
# - Sweet honey + warm chilli + salty crunch is the twist: three
#   flavours on one slice, each named so the reader can taste it.
# - Method stays to one pan, ~2 minutes, quantities in every step;
#   the flip is named ("flipping once") so both sides crisp evenly.

TITLE = "Midnight Brown-Butter Honey Toast"

BREAD = "One thick slice of white bread."

INGREDIENTS = (
    "1 tbsp salted butter, 1 tsp honey, "
    "a pinch of chilli flakes, a pinch of flaky sea salt."
)

METHOD = (
    "Melt the butter in a pan over medium heat until it foams, turns "
    "golden, and smells like toasted hazelnuts -- about 90 seconds. "
    "Fry the bread in it, flipping once, until both sides go deep "
    "amber and crisp."
)

FINISH = (
    "Lift onto a plate, drizzle the honey in slow ribbons so it pools "
    "in the craters, then scatter the chilli flakes and salt. Sweet, "
    "salty, warmly spiced, with a shattering crunch. Eat it standing "
    "up, over the sink, at midnight."
)

RECIPE = "\n\n".join([TITLE, f"{BREAD} {INGREDIENTS}", METHOD, FINISH])

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = RECIPE.strip() + "\n"
    if not (1 <= len(text.strip()) <= 600):
        raise ValueError(f"entry must be 1-600 characters, got {len(text.strip())}")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
