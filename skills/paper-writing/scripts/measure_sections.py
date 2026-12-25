#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["pymupdf"]
# ///
"""Pages taken by each part of a compiled paper, for comparison with "Space" in references/craft/layout.md.

Usage: uv run measure_sections.py paper.pdf [more.pdf ...] [--heading-size 12]

One paper: one line per section. Several papers: median and middle half per kind of part. Two-column layouts with bold
numbered section headings of one size (ACL and similar); set --heading-size for another template. Floats count to the
section they stand in. Kinds are guessed from heading words, so read the per-section output for a paper that matters.
"""
import argparse
import collections
import itertools
import re
import statistics as st

import pymupdf

KINDS = (("introduction", ("introduction",)), ("related work", ("related", "background", "prior work")),
         ("conclusion", ("conclusion", "concluding")), ("end", ("limitation", "references", "acknowledg", "ethic")),
         ("discussion", ("discussion",)), ("results", ("experiment", "result", "evaluation", "analys", "finding")))
UNNUMBERED = ("abstract", "limitations", "limitation", "references", "conclusion")


def kind(title):
    return next((k for k, words in KINDS if any(w in title.lower() for w in words)), "problem/method/data")


def sections(path, size):
    """[(title, start)] with positions in pages, and the number of captions before the end of the main text."""
    heads, captions = [], []
    for n, page in enumerate(pymupdf.open(path)):
        w, h, number = page.rect.width, page.rect.height, None
        for block in page.get_text("dict")["blocks"]:
            for line in block.get("lines", []):
                text = "".join(s["text"] for s in line["spans"]).strip()
                x, y = line["bbox"][:2]
                at = n + (x > w / 2) / 2 + max(0, min(1, (y - 70) / (h - 140))) / 2
                if re.match(r"(Figure|Table) \d+:", text):
                    captions.append(at)
                big = abs(max((s["size"] for s in line["spans"]), default=0) - size) < 0.2
                if not big or not any(re.search("Bold|Medi|BX", s["font"]) for s in line["spans"]):
                    continue
                numbered = re.match(r"\d{1,2}\.?\s+([A-Z].+)$", text)
                if re.fullmatch(r"\d{1,2}\.?", text):
                    number = y
                elif numbered or (number is not None and abs(y - number) < 3) or text.lower() in UNNUMBERED:
                    heads.append((at, numbered[1] if numbered else text))
    heads.sort()
    end = next((at for at, t in heads if kind(t) == "end"), None)
    if end is None or not any(kind(t) == "introduction" for _, t in heads):
        return None
    main = [(t, b - a) for (a, t), (b, _) in itertools.pairwise(heads) if a < end]
    return main, end, sum(c < end for c in captions)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pdf", nargs="+")
    ap.add_argument("--heading-size", type=float, default=12)
    args = ap.parse_args()
    found = {p: r for p in args.pdf if (r := sections(p, args.heading_size))}
    print(f"{len(found)} of {len(args.pdf)} papers read")
    if len(args.pdf) == 1:
        for parts, end, floats in found.values():
            for title, pages in parts:
                print(f"  {pages:5.2f}  {100 * pages / end:3.0f}%  {title}")
            print(f"  main text ends after {end:.1f} pages; {floats} figures and tables")
        return
    totals = collections.defaultdict(list)
    for parts, end, floats in found.values():
        one = collections.Counter()
        for title, pages in parts:
            if title.lower() != "abstract":
                one[kind(title)] += pages
        for k, v in one.items():
            totals[k].append(v)
        totals["figures and tables"].append(floats)
        totals["main text"].append(end)
    for k, v in totals.items():
        q = st.quantiles(v, n=4) if len(v) > 1 else v * 3
        print(f"  {k:20} in {len(v):3}  median {q[1]:.2f}  middle half {q[0]:.2f}-{q[2]:.2f}")


if __name__ == "__main__":
    main()
