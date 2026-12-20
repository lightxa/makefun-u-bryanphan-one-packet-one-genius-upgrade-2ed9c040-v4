"""One packet, one genius upgrade.

Candidates considered:
1. A fried egg on top, classic but predictable.
2. Cheese melted through the broth, rich but heavy.
3. Seasoning whisked into hot noodle water with peanut butter,
   chili crisp, and lime, then tossed back over the noodles.

Judge reasoning: the third upgrade is one practical move with
three vivid flavours. Glossy, spicy, and bright sells the bowl
before the first bite, and any home cook can do it tonight.
"""

import os
from pathlib import Path


LINE = (
    "Whisk the seasoning packet into hot noodle water with a "
    "spoon of peanut butter, chili crisp, and lime, then toss the "
    "noodles back in for a glossy, spicy, restaurant-rich sauce."
)


def build_entry() -> str:
    """Return the final single sentence entry."""
    text = LINE.strip()
    assert text
    assert "\n" not in text
    assert len(text) <= 180
    assert "chili crisp" in text
    return text


def output_dir() -> Path:
    """Resolve where the entry file should be written."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = Path(raw)
    path.mkdir(parents=True, exist_ok=True)
    return path


def main() -> None:
    entry = build_entry()
    target = output_dir() / "entry.txt"
    target.write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
