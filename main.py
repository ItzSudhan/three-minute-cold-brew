"""Write a one-recipe cold brew concentrate entry to $MAKEFUN_OUTPUT_DIR/entry.txt."""
import os

RECIPE = (
    "1) 100g coffee, coarse as sea salt. "
    "2) Secret: sieve out bitter dust. "
    "3) Stir in 500g cold water (1:5), 10s. "
    "4) Lid, fridge 18h. "
    "5) Paper-filter, no squeeze. "
    "6) Mix 1:2 with water."
)


def main():
    assert 1 <= len(RECIPE) <= 180, len(RECIPE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
