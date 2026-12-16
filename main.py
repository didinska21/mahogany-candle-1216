"""Mahogany Teakwood candle entry writer.

Mechanism: the finished entry text is kept as one immutable constant
below and written verbatim to the output file, so the published recipe
never drifts between runs. The blend maths it documents is a 200 g fill
at 9% fragrance load: 182 g soy-coconut wax plus 18 g fragrance oils
split 6/5/4/3 g across the four public notes.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

ENTRY = 'Mahogany Teakwood, Kitchen-Poured — 200 g candle, 9% fragrance load, 4 public notes. An original inspired-by blend, not the proprietary formula.\nWeigh: 182 g soy-coconut wax; fragrance 18 g total — mahogany 6 g, black teakwood 5 g, dark oak 4 g, frosted lavender 3 g (182 + 18 = 200 g fill). Wick: one CD-18 cotton wick (0.8 g), centred in a 200 g heat-safe jar about 75 mm across.\n1) Melt wax in a double boiler to 75°C, never over direct heat; warm the jar so the pour sets smooth.\n2) Cool to 65°C; stir fragrance in slowly for 2 minutes so it binds instead of burning off. The lavender reads frosted and cool over the dark woods.\n3) Pour at 60°C in one slow stream; tap the jar to release bubbles and keep the wick centred.\n4) Cool undisturbed 24 hours, lid, then cure 14 days before the first burn for full scent throw.\nSafety: trim the wick to 5 mm before every burn, burn at most 4 hours (the melt pool should reach the edge in 2-3 hours), and never leave it unattended.'

def main():
    """Write ENTRY verbatim to OUTPUT_PATH, creating the directory first.

    The write is deliberately a plain UTF-8 text dump with no trailing
    newline added: the entry's own safety line (trim to 5 mm, burn at
    most 4 hours, never unattended) must reach the reader exactly as
    authored, byte for byte.
    """
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
