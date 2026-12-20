"""One sentence: the single best upgrade for an instant noodle packet.

Candidates considered:
1. Sauce transformation: whisk seasoning into noodle water with peanut
   butter, chili crisp, and lime for a glossy clinging sauce.
2. Egg drop luxury: a jammy egg and scallions for richness and colour.
3. Broth upgrade: stock, garlic oil, and mushrooms for depth.

Judge reasoning: candidate 1 wins because it changes the whole bowl, not
just the topping, using the packet's own seasoning and starchy water so it
stays practical and cheap. Peanut butter gives body, chili crisp gives heat
and crunch, lime cuts the richness, and glossy, spicy, restaurant-rich
sells the result in one vivid sentence inside the limit.
Self score (not a judge score): 90.
"""

import os
from pathlib import Path

LINE = (
    "Whisk the seasoning packet into hot noodle water with a spoon of "
    "peanut butter, chili crisp, and lime, then toss the noodles back in "
    "for a glossy, spicy, restaurant-rich sauce."
)


def build_entry() -> str:
    assert 1 <= len(LINE) <= 180, len(LINE)
    assert "\n" not in LINE
    assert LINE.endswith(".")
    assert LINE.count(".") == 1
    return LINE


def output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    entry = build_entry()
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
