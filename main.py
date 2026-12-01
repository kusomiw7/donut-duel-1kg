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

ENTRY = """High-Protein Donuts (1 kg flour, about 24)
Mix: 1000 g high-protein flour, 12 g instant yeast, 100 g sugar, 10 g salt, 2 eggs, 480 ml warm milk, 80 g soft butter.
Knead 10-12 min until smooth and elastic and it passes the windowpane test; rest 15 min.
Proof 60-90 min at 26\u00b0C until doubled.
Roll 1.5 cm thick, cut rings, proof 30 min until puffy and slow to spring back.
Fry at 175\u00b0C, 60-90 s per side, until golden.
Toppings: (1) Vanilla glaze: 200 g icing sugar, 3 tbsp milk, 1 tsp vanilla. (2) Cinnamon sugar: 100 g sugar, 2 tsp cinnamon, toss warm.
Tips: (1) Keep oil 170-180\u00b0C with a thermometer; cool oil makes greasy donuts. (2) Don't crowd the pot; fry 3-4 at a time. (3) Drain on a wire rack, not paper, so the crust stays crisp."""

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
