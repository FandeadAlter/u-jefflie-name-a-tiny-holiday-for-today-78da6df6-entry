"""Blurry Photo Day: a tiny holiday for today, in 139 characters."""

import os

ENTRY = (
    "Blurry Photo Day: rescue one out-of-focus photo from deletion, "
    "caption what you felt—not what you see—and send it to someone "
    "who was there."
)


def check(entry: str) -> str:
    """The brief: one line, at most 140 characters, no stray whitespace."""
    assert entry == entry.strip(), "entry has leading/trailing whitespace"
    assert "\n" not in entry, "entry must be a single line"
    assert 1 <= len(entry) <= 140, f"entry is {len(entry)} chars, limit 140"
    return entry


def main() -> None:
    entry = check(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry)
    print(entry)


if __name__ == "__main__":
    main()
