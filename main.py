#!/usr/bin/env python3
"""Cold Ash, Warm Skin: a weighed Santal 33-inspired kitchen formula.

Writes the entry text (at most 1000 characters) to /output/entry.txt.
Run with --check to validate the recipe without writing anything.
"""

import sys
from pathlib import Path

TITLE = "Cold Ash, Warm Skin: 50 g Santal, Weighed"

# (note, grams as supplied) for a 9.00 g fragrance concentrate.
# Potent materials are named at the predilution a home perfumer buys,
# so the grams below are what actually goes on the scale.
TOP = [
    ("cardamom CO2", 0.35),
    ("bergamot FCF", 0.30),
    ("violet leaf abs. 1% in DPG", 0.40),
]
HEART = [
    ("orris butter", 0.45),
    ("methyl ionone gamma", 0.70),
    ("rose absolute", 0.15),
    ("ambrette seed CO2", 0.25),
]
BASE = [
    ("sandalwood oil", 1.80),
    ("Sandalore", 1.20),
    ("Iso E Super", 1.40),
    ("Atlas cedar", 0.70),
    ("cypriol", 0.25),
    ("birch tar 1% in DPG", 0.20),
    ("ambroxan", 0.45),
    ("ethylene brassylate", 0.40),
]
ETHANOL_G = 41.00  # perfumer's alcohol; 9 g in 50 g total = 18% EDP


def section(name, notes):
    parts = ", ".join(f"{note} {grams:.2f} g" for note, grams in notes)
    return f"{name}: {parts}."


def build_entry():
    lines = [
        TITLE,
        "50.00 g at 18%: 9.00 g concentrate + 41.00 g perfumer's alcohol.",
        section("Top", TOP),
        section("Heart", HEART),
        section("Base", BASE),
        "Weigh base, heart, then top into glass; swirl, cap, rest 48 h. Add "
        "alcohol, shake, macerate 14 days dark (shake daily week one), chill "
        "overnight, coffee-filter, rest 48 h.",
        "Sandalwood/Sandalore give the cream; cedar, cypriol and trace birch "
        "tar dry it to cold ash; cardamom/violet leaf keep it green, orris "
        "and ambrette warm it on skin.",
        "Safety: patch-test inside the elbow, wait 24-48 h, stop if it itches "
        "or reddens. Keep off broken skin, away from flame; check each "
        "supplier's IFRA limit before wearing or sharing.",
    ]
    return "\n".join(lines) + "\n"


def check(entry):
    concentrate = sum(g for _, g in TOP + HEART + BASE)
    assert abs(concentrate - 9.00) < 1e-9, concentrate
    assert abs(concentrate + ETHANOL_G - 50.00) < 1e-9
    assert abs(concentrate / 50.00 - 0.18) < 1e-9
    # No single note may swamp the concentrate.
    assert max(g for _, g in TOP + HEART + BASE) <= 0.25 * concentrate
    assert 1 <= len(entry) <= 1000, len(entry)
    for word in ("Top", "Heart", "Base", "18%", "macerate", "patch-test"):
        assert word in entry, word
    for note, _ in TOP + HEART + BASE:
        assert note in entry, note
    return len(entry)


def main():
    entry = build_entry()
    count = check(entry)
    if "--check" in sys.argv:
        print(f"ok: {count} characters, concentrate 9.00 g, total 50.00 g")
        print(entry)
        return
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(entry, encoding="utf-8")
    except OSError:
        out = Path("output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(entry, encoding="utf-8")
    print(f"wrote {out} ({count} characters)")


if __name__ == "__main__":
    main()
