#!/usr/bin/env python3
"""Kitchen Perfumery inspired-by Black Opium recipe entry."""
import os

ENTRY = """MIDNIGHT ROAST, NO SUGAR — 100 g inspired-by perfume
Weigh: black coffee absolute 3.6 g, vanilla absolute 3.2 g, jasmine absolute 1.1 g, orange blossom absolute 0.9 g, pear accord 0.7 g, pink pepper oil 0.35 g, patchouli oil 1.7 g, cedarwood oil 2.45 g, perfumer's alcohol 86 g.
In an amber bottle mix patchouli, cedar, vanilla and coffee first, then florals, pear and pepper; add alcohol last, swirl until dissolved, never heat. Cap and date it; macerate 14 days in a dark cupboard, shaking gently daily for week one. Rest 7 more days to cure, chill 2 hours, paper-filter into a spray bottle if cloudy.
Bitter coffee leads, vanilla rounds it into a dark gourmand—not a cafe drink—restrained florals/pear lift the middle, pepper sparks, patchouli-cedar dry down woody.
Safety: patch-test inside the elbow, wait 24 hours, stop if irritated. Avoid eyes, broken skin, children and flames; obey each supplier's IFRA limits. Not any proprietary formula."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    data = open("/output/entry.txt", "rb").read()
    assert data == ENTRY.encode()
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)

if __name__ == "__main__":
    main()
