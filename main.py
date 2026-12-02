#!/usr/bin/env python3
"""Midnight Toast Recipe Contest entry.

Writes one short toast recipe to /output/entry.txt:
one slice of bread, at most four ordinary pantry ingredients,
steps a first-time cook can follow in minutes.
No network, no input, no dependencies -- stdlib only.
"""

import os

RECIPE = """Midnight Brown-Butter Honey Toast

One thick slice of white bread. 1 tbsp salted butter, 1 tsp honey, a pinch of chilli flakes, a pinch of flaky sea salt.

Melt the butter in a pan over medium heat until golden and nutty -- about 90 seconds. Fry the bread in it until crisp and amber at the edges. Lift onto a plate, drizzle the honey in slow ribbons so it pools in the craters, then scatter the chilli flakes and salt. Sweet, salty, warmly spiced, with a shattering crunch. Eat it standing up, over the sink, at midnight."""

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
