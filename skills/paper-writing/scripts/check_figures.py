#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["pymupdf"]
# ///
"""Figure checks on a compiled paper PDF.

Reports:
  - raster images (image objects, such as PNG plots or screenshots) and their effective resolution on the page; anything below
    --min-dpi (default 300) will look soft in print, and a raster where a
    vector drawing was possible (plots, diagrams) should be re-exported as PDF;
  - fonts that are not embedded, or are Type 3 (bitmap fonts, typically from
    old matplotlib or screenshots), which some venues reject;

Usage:
    uv run check_figures.py paper.pdf [--min-dpi 300]

Exit status is 1 if any problem is found.
"""

import argparse
import sys

import pymupdf


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pdf")
    ap.add_argument("--min-dpi", type=float, default=300)
    args = ap.parse_args()

    doc = pymupdf.open(args.pdf)
    problems = 0

    for number, page in enumerate(doc):
        inline = 0
        for info in page.get_image_info(xrefs=True):
            box = pymupdf.Rect(info["bbox"])
            if box.width < 20 or box.height < 20:
                continue  # icons and bullets
            if not info["xref"]:
                inline += 1  # slide software renders shadows and gradients this way
                continue
            dpi = min(info["width"] / (box.width / 72), info["height"] / (box.height / 72))
            if dpi < args.min_dpi:
                problems += 1
                print(f"  raster image, page {number + 1}: {info['width']}x{info['height']} px "
                      f"shown at {box.width:.0f}x{box.height:.0f} pt = {dpi:.0f} dpi")

        if inline:
            print(f"  note, page {number + 1}: {inline} inline rasters (usually shadows or gradient "
                  f"fills from slide software); check none is content")


    seen = set()
    for number, page in enumerate(doc):
        for xref, ext, kind, name, *_ in page.get_fonts():
            if name in seen:
                continue
            seen.add(name)
            if kind == "Type3":
                problems += 1
                print(f"  Type 3 font {name!r}, first on page {number + 1}")
            elif not ext:
                problems += 1
                print(f"  font not embedded {name!r}, first on page {number + 1}")

    print(f"{problems} problems")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
