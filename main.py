#!/usr/bin/env python3
"""Midnight peanut-chili noodles from pure pantry staples.

The card is fixed text, so every run writes the same rescue
recipe: spaghetti, peanut butter, soy, vinegar, chili heat and
the starchy cooking water that turns them into a glossy sauce.
"""

import os
from pathlib import Path

CARD = """MIDNIGHT PEANUT-CHILI NOODLES (serves 1, 12 min)
Need: 90 g spaghetti; 2 Tbsp (32 g) peanut butter; 1 Tbsp soy
sauce; 2 tsp rice vinegar; 1 tsp sugar; 1/2 tsp chili flakes;
1/4 tsp garlic powder; 1 tsp oil; salt; optional 80 g frozen peas.
1. Boil spaghetti in 1 litre well-salted water, 1 minute shy of
packet time. Peas go in for the last 2 minutes.
2. Meanwhile whisk peanut butter, soy, vinegar, sugar, garlic and
chili in your eating bowl; stiff is fine.
3. Save 120 ml hot pasta water, then drain the noodles.
4. Whisk 3 Tbsp of that water into the sauce. Tip in the hot
noodles and toss off the heat, adding water 1 Tbsp at a time
(about 5 total) until glossy, not soupy.
5. Rest 1 minute so the sauce clings. Taste: extra vinegar for
brightness, a pinch of salt if it tastes flat.
Pro tip: sizzle the chili flakes in warm oil for 20 seconds off
the heat first. Bloomed chili tastes toasty and twice as hot.
"""


def main() -> None:
    # Brief asks for 600 to 950 characters; the gate caps at 1000.
    text = CARD.strip()
    assert 600 <= len(text) <= 950, len(text)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
