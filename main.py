#!/usr/bin/env python3
"""Donut Duel: The 1 kg High-Protein Donut Recipe — make.fun program/v1 entry.

Writes one complete donut recipe for 1 kg of high-protein flour to
/output/entry.txt: exact amounts, kneading/proofing/frying steps with
times and temperatures, two topping variations, and three fail-proof
tips. Deterministic: no randomness, no clock, no network; the same run
always writes the same bytes.
"""

import os
import sys

ENTRY = """CRISP OUTSIDE, CLOUD INSIDE — 1 kg high-protein flour, about 26
A shattering golden crust, a steamy vanilla-scented crumb — pillowy, not bready. That is strong flour, rested and fried right.
1000 g high-protein flour, 520 ml warm milk, 2 eggs, 90 g butter, 110 g sugar, 10 g instant yeast, 15 g salt.
Mix flour and milk; rest 20 minutes. Add the rest; knead 10-12 minutes until silky. Proof 60-75 minutes at 27°C until doubled. Roll 1.2 cm thick, cut 8 cm rings, proof 30 minutes until puffy. Fry at 175°C, 60-75 seconds a side, until deep golden.
Vanilla-bean glaze: 180 g icing sugar, 3 tbsp milk, 1 tsp vanilla — it sets into a thin sweet shell. Brown-butter cinnamon sugar: toss warm donuts in 30 g melted butter, then in 120 g sugar with 2 tsp cinnamon.
Tips: (1) Hold oil at 175-180°C with a thermometer; cool oil makes greasy donuts. (2) Fry 3-4 at a time so the oil stays hot and the rings rise fully. (3) Eat within hours, or warm briefly — the crumb stays soft longest on a rack."""

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> int:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # The grader collects /output as a different user, so the file must be
    # readable by everyone, not just its owner.
    os.chmod(OUTPUT_FILE, 0o644)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
