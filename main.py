"""Perfect Iced Matcha Latte - grams recipe for make.fun.

Writes one short English recipe to /output/entry.txt. The recipe
whisks ceremonial matcha thick at 1:15 (3g to 45g water at 75C) so the
melting ice dilutes the drink to balance instead of washing it
out, dissolves the sweetener in the warm matcha so it never sinks,
and layers the matcha over cold milk and ice.
"""

import os

TEXT = """Perfect Iced Matcha Latte (1 glass)
Ingredients: 3g ceremonial matcha, 45g water at 75C, 120g cold milk, 12g honey or syrup, 100g ice.
1. Sift matcha into a bowl. Add water, whisk in a fast W motion 20 seconds until smooth and foamy.
2. Stir sweetener into the warm matcha until dissolved.
3. Fill a glass with ice, pour in the milk.
4. Pour matcha slowly over ice so it layers on top. Stir before drinking.
Tip: whisk thick at 1:15 (3g:45g) - melting ice dilutes it to balance, not to a wash-out."""


# Why 1:15 wins for an iced drink: a standard 1:30 whisk tastes
# right hot but goes thin once 100g of ice starts melting into it.
# Whisking at 3g:45g keeps the matcha vivid, and the melt brings
# the total toward a balanced strength by the last sip. Sifting
# first and whisking in a W (not circles) breaks lumps and builds
# the foam that lets the matcha sit on the milk in a clean layer.


def check_gate(text):
    """Mirror the sealed gate: UTF-8 text of 1-500 chars, not only whitespace."""
    if not text.strip():
        raise SystemExit("gate: entry is only whitespace")
    if not 1 <= len(text) <= 500:
        raise SystemExit(f"gate: entry is {len(text)} chars, outside 1-500")
    text.encode("utf-8")  # raises if not encodable as UTF-8


def normalize(text):
    """Trim trailing spaces per line and end with exactly one newline."""
    lines = [line.rstrip() for line in text.strip().splitlines()]
    return "\n".join(lines) + "\n"


def main():
    entry = normalize(TEXT)
    check_gate(entry.rstrip("\n"))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
