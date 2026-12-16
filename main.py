import os

ENTRY = """The Fridge-Door Cheese Crisp

Ingredients (exactly 3):
1. 1 flour tortilla
2. A handful of shredded cheddar
3. A spoonful of pickled jalapenos

At 2 AM, heat a dry pan. Lay in the tortilla, scatter most of the cheddar over half, and dot on the jalapenos, shaken dry so nothing goes soggy. Fold, press gently, sprinkle the last cheddar on top, and flip once so it fries into a lacy, golden crust. About a minute per side.

Eat it standing at the counter, cheese pulling in strings: crunchy, salty, tangy, with a warm kick. One pan, no plate, three minutes from fridge to first bite.
"""


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 600, len(text)
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)
    print(f"\n[{len(text)} characters]")


if __name__ == "__main__":
    main()
