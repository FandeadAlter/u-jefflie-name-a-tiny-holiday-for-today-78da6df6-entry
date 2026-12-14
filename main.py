"""Blurry Photo Day: a tiny holiday for today, in 137 characters."""

import os

ENTRY = (
    "Blurry Photo Day: rescue one out-of-focus photo, caption what you "
    "remember feeling—not what you see—and send it to someone who was there."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
