#!/usr/bin/env python3
"""Kitchen Perfumery: an original inspired-by La Vie Est Belle recipe.

Writes one short DIY perfume recipe (built only from the public notes)
to /output/entry.txt for the make.fun program/v1 harness.
Blend check: top 1.00g + heart 1.80g + base 3.20g = 6.00g fragrance,
plus 24.00g perfumer's alcohol = 30.00g total at a 20% fragrance load.
Stdlib only, deterministic, no network, no input.
"""
import os

ENTRY = """Sweet Life, Kitchen Batch - inspired by La Vie Est Belle (original blend from its public notes, 30.00g spray)
Use fragrance/essential oils sold for perfumery. Top: blackcurrant 0.40g, pear 0.60g. Heart: iris 0.60g, jasmine 0.70g, orange blossom 0.50g. Base: praline 1.20g, vanilla 0.90g, patchouli 0.40g, tonka bean 0.70g. Carrier: perfumer's alcohol (96% ethanol) 24.00g. Total 30.00g (20% fragrance).
1) Tare a clean glass bottle on a 0.01g scale. 2) Weigh base oils in first, then heart, then top; swirl 30 seconds. 3) Add alcohol, cap, shake 1 minute until clear. 4) Macerate in a dark cupboard 14 days, shake 10 seconds daily; then decant into a spray bottle.
Patch test: dab a little on your inner elbow, wait 24 hours, and do not wear it if skin reddens or itches."""


def main():
    text = ENTRY + "\n"
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
    except OSError:
        # Local fallback when /output is not writable (never in the sandbox).
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w",
                  encoding="utf-8", newline="\n") as f:
            f.write(text)
    print(text, end="")


if __name__ == "__main__":
    main()
