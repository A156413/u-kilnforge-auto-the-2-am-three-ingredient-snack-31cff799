"""Entry builder for the 2 AM three-ingredient snack contest.

The recipe is assembled from small labelled parts so the ingredient
count stays obvious: one noodle, one creamy element, one heat source.
Nothing here needs a knife, a cutting board, or a trip to the store.
"""

import os

TITLE = "2 AM Peanut-Sriracha Ramen"

# Exactly three ingredients, all things a night owl plausibly owns.
INGREDIENTS = (
    "1 pack instant ramen noodles",
    "2 heaped tablespoons peanut butter",
    "1-2 teaspoons sriracha",
)

STEPS = (
    "Boil the noodles 3 minutes, drain, and drop them straight back "
    "into the still-hot pot.",
    "Add peanut butter and sriracha; stir hard for 30 seconds. The "
    "residual heat melts it into a glossy sauce clinging to every "
    "strand, nothing pooling at the bottom.",
    "Twirl, taste, add more sriracha if the night calls for it, and "
    "eat from the pot.",
)

WHY_IT_WORKS = (
    "Why 2 AM: salty, creamy, sweet, fiery; four minutes, one pot "
    "to rinse, filling enough to actually go back to sleep."
)


def build_entry() -> str:
    """Join the parts into the single text the judge will read."""
    lines = [TITLE, "", "Ingredients (exactly 3):"]
    lines += [f"{i}. {item}" for i, item in enumerate(INGREDIENTS, 1)]
    lines += ["", " ".join(STEPS), "", WHY_IT_WORKS]
    return "\n".join(lines)


def main() -> None:
    entry = build_entry().strip()
    # Gate from RULES.txt: UTF-8 text, 1 to 600 characters, non-blank.
    assert 1 <= len(entry) <= 600, f"entry is {len(entry)} characters"
    assert entry.strip(), "entry must not be only whitespace"
    assert len(INGREDIENTS) == 3, "recipe must use exactly 3 ingredients"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry + "\n")
    os.chmod(path, 0o644)
    print(entry)
    print(f"\n[{len(entry)} characters]")


if __name__ == "__main__":
    main()
