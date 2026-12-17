#!/usr/bin/env python3
"""Write one short iced matcha latte recipe, in grams, to the entry file."""

import os
import sys

RECIPE = """Iced Matcha Latte (1 glass)
4g ceremonial matcha
40g water, 80°C (176°F)
150g cold whole milk
12g simple syrup (1:1)
100g ice

1. Sift matcha into a bowl. Add water; whisk briskly in a W motion for 20 seconds, until smooth and frothy, with no lumps.
2. Put the ice in a glass. Pour in the milk and syrup; stir once.
3. Slowly pour the matcha over the ice so it layers on top. Stir before drinking.

Tip: 80°C, never boiling: hotter water makes ceremonial matcha bitter and dull.
"""


def main() -> int:
    text = RECIPE
    # Self-check against the gate: UTF-8 text, 1-500 characters, not blank.
    encoded = text.encode("utf-8")  # raises if not encodable as UTF-8
    if not text.strip():
        print("error: recipe is empty", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 500:
        print(f"error: recipe is {len(text)} characters, limit is 500",
              file=sys.stderr)
        return 1

    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "wb") as f:
        f.write(encoded)
    print(f"wrote {len(text)} characters to {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
