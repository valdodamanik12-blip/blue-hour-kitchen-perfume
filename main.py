"""Write the kitchen-perfumery recipe entry to entry.txt.

Candidate notes (weighed in-session):
A. Alcohol spray, 50 g, woody-anchored pyramid — chosen: closest to the
   Bleu style (bright citrus opening, ginger spice, cedar/incense dry-down)
   and every weight is measurable on a 0.1 g kitchen scale.
B. Carrier-oil roll-on, 30 g — softer and simpler, but the citrus top
   sits flat in oil and projection is weak.
C. Citrus-heavy 20% spray — sparkling for an hour, then thin; the base
   was too light to anchor it.
"""

import os

ENTRY = """Blue-hour kitchen perfume (makes 50 g)
Top: lemon oil 2.6 g, mint oil 0.5 g (3.1 g).
Heart: grapefruit oil 1.9 g, ginger oil 1.1 g (3.0 g).
Base: cedarwood oil 1.9 g, sandalwood oil 1.4 g, incense oil 0.6 g (3.9 g).
Oils total 10.0 g; add perfumer's alcohol 40.0 g (50.0 g in all).
1. On a 0.1 g kitchen scale, weigh the base oils into a clean dark glass bottle, then the heart, then the top.
2. Pour in the alcohol slowly, cap, label with the date, and shake for 30 seconds.
3. Macerate 14 days in a cool, dark cupboard, shaking gently once a day for the first week. Rest 2 more days, then spray.
Patch test first: dab one drop on your inner forearm and wait 24 hours; do not use if it turns red or itchy. Keep away from eyes and flames, and keep sprayed skin out of strong sun.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
