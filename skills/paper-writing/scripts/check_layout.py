#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["pymupdf"]
# ///
"""Layout checks on a compiled paper PDF.

Reports, page by page:
  - short last lines: a paragraph whose last line is narrower than a fraction
    of its column (default: a third), or has at most three words and is
    narrower than half of it. Six words or more are never short;
  - the last line of a paragraph alone at the top of a column;
  - column gaps: a column whose content stops more than a few lines above
    the bottom of the text block, on pages before the end of the main text;
  - where the main text ends, and about how many lines are left before the
    page limit, if an end marker (a heading such as "Limitations" or
    "References") and a page limit are given.

A column that only looks full because its spaces were stretched is found by
check_tightness.py, from the LaTeX source.

Works on one- and two-column layouts. The body font size is taken as the
most common size in the document; body text is assumed justified, so a
body-size line much narrower than its column ends a paragraph. Headings
(bold), centred lines (equations), lead-ins ending with a colon, monospaced
code, numbered algorithm lines and indented lines are skipped.

Usage:
    uv run check_layout.py paper.pdf \
        [--end-marker HEADING] [--page-limit N] [--short 0.33] [--gap 1]

Exit status is 1 if any problem is found, so it can gate a build.
"""

import argparse
import collections
import re
import sys

import pymupdf

MONO = ("Mono", "Inconsolata", "Typewriter", "Courier", "TT")


def body_size(doc):
    sizes = collections.Counter()
    for page in doc:
        for block in page.get_text("dict")["blocks"]:
            for line in block.get("lines", []):
                for span in line["spans"]:
                    sizes[round(span["size"], 1)] += len(span["text"].strip())
    return sizes.most_common(1)[0][0]


def page_lines(page, size):
    """Body-size text lines of a page: (y0, y1, x0, x1, text, bold, mono)."""
    lines = []
    for block in page.get_text("dict")["blocks"]:
        for line in block.get("lines", []):
            spans = [s for s in line["spans"] if s["text"].strip()]
            if not spans:
                continue
            if not abs(max(s["size"] for s in spans) - size) <= 0.6:
                continue
            x0, y0, x1, y1 = line["bbox"]
            text = " ".join(s["text"].strip() for s in spans)
            bold = "Bold" in spans[0]["font"] or "Medi" in spans[0]["font"]  # a heading may end in math
            mono = all(any(m in s["font"] for m in MONO) for s in spans)
            lines.append((y0, y1, x0, x1, text, bold, mono))
    return lines


def columns(page, lines):
    """Split lines into columns by the page centre when the page has two."""
    mid = page.rect.width / 2
    right = [l for l in lines if l[2] > mid - 5]
    if len(right) < 5:
        return [lines]
    return [[l for l in lines if l[2] <= mid - 5], right]


def merge_rows(col):
    """Join spans on the same baseline into one row."""
    rows = {}
    for y0, y1, x0, x1, text, bold, mono in sorted(col):
        key = next((k for k in rows if abs(k - y0) < 3), y0)
        r = rows.get(key)
        rows[key] = (y0, y1, x0, x1, text, bold, mono) if r is None else (
            r[0], max(r[1], y1), min(r[2], x0), max(r[3], x1),
            (r[4] + " " + text).strip(), r[5] and bold, r[6] and mono)
    return [rows[k] for k in sorted(rows)]


def content_bottom(page, x0, x1, footer):
    """Lowest content (text, drawings, images) within a column, above the footer."""
    bottom = 0
    for block in page.get_text("blocks"):
        bx0, _by0, bx1, by1, text = block[:5]
        if by1 > footer or bx1 < x0 or bx0 > x1 or re.fullmatch(r"\s*\d+\s*", text):
            continue  # page and line numbers
        bottom = max(bottom, by1)
    for item in page.get_drawings():
        r = item["rect"]
        if r.y1 <= footer and r.x1 >= x0 and r.x0 <= x1 and r.height < page.rect.height * 0.9:
            bottom = max(bottom, r.y1)
    for info in page.get_image_info():
        r = pymupdf.Rect(info["bbox"])
        if r.y1 <= footer and r.x1 >= x0 and r.x0 <= x1:
            bottom = max(bottom, r.y1)
    return bottom


def is_short(text, share, limit):
    """A last line that looks abandoned: little of the column is filled, by a few words."""
    words = len(re.findall(r"[^\W_][^\s]*", text))
    return words < 6 and (share < limit or (words <= 3 and share < 0.5))


def abstract_rows(page, size):
    """The abstract's printed rows (y, x0, x1, text), from its heading down to the next larger text.

    Review line numbers cut the abstract into many blocks, so it is put together by position.
    """
    spans = [s for b in page.get_text("dict")["blocks"] for l in b.get("lines", []) for s in l["spans"] if s["text"].strip()]
    head = next((s for s in spans if s["text"].strip().lower().rstrip(".") == "abstract"), None)
    if not head:
        return []
    middle, rows = (head["bbox"][0] + head["bbox"][2]) / 2, []
    lines = [(l["bbox"], l["spans"]) for b in page.get_text("dict")["blocks"] for l in b.get("lines", [])]
    lines = [(box, "".join(s["text"] for s in ss), max(s["size"] for s in ss)) for box, ss in lines if box[1] > head["bbox"][3] - 1]
    lines = [l for l in lines if l[1].strip() and not l[1].strip().isdigit()]
    column = [l for l in lines if l[0][0] < middle < l[0][2]]
    if not column:
        return []
    left, right = column[0][0][0] - 2, column[0][0][2] + 4
    for box, text, height in sorted(lines, key=lambda l: (round(l[0][1]), l[0][0])):
        if box[0] < left or box[2] > right:
            if box[0] < middle < box[2]:
                break
            continue
        if height > size - 0.3:
            break
        if rows and abs(rows[-1][0] - box[1]) < 3:
            y, x0, x1, before = rows[-1]
            rows[-1] = (y, min(x0, box[0]), max(x1, box[2]), before + " " + text)
        else:
            rows.append((box[1], box[0], box[2], text))
    return rows


def float_text(doc, size, short):
    """Yield (page, kind, last line) for each caption, and the abstract, that ends on a short line.

    Captions and the abstract are set smaller than the body, so the body pass
    does not see them.
    """
    rows = abstract_rows(doc[0], size)
    if len(rows) > 5:
        x0, x1 = min(r[1] for r in rows), max(r[2] for r in rows)
        if is_short(rows[-1][3], (rows[-1][2] - rows[-1][1]) / (x1 - x0), short):
            yield 1, "abstract", rows[-1][3].strip()
    for number, page in enumerate(doc):
        for block in page.get_text("dict")["blocks"]:
            lines = [
                l for l in block.get("lines", [])
                if any(s["text"].strip() and not s["text"].strip().isdigit() for s in l["spans"])
            ]  # digit-only lines are review line numbers
            if len(lines) < 2:
                continue
            text = " ".join(s["text"] for l in lines for s in l["spans"]).lstrip()
            caption = text.startswith(("Figure", "Table", "Algorithm", "Listing"))
            if not caption:
                continue
            width = max(l["bbox"][2] - l["bbox"][0] for l in lines)
            last = lines[-1]
            if is_short("".join(s["text"] for s in last["spans"]), (last["bbox"][2] - last["bbox"][0]) / width, short):
                yield number + 1, "caption", "".join(s["text"] for s in last["spans"]).strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pdf")
    ap.add_argument("--end-marker", help="heading that follows the main text")
    ap.add_argument("--page-limit", type=int, help="pages allowed for the main text")
    ap.add_argument("--short", type=float, default=0.33, help="short-line fraction of the column")
    ap.add_argument("--gap", type=float, default=1.0, help="column gap to report, in lines")
    args = ap.parse_args()

    doc = pymupdf.open(args.pdf)
    size = body_size(doc)
    problems = 0

    end_page = len(doc) - 1
    if args.end_marker:
        for i, page in enumerate(doc):
            hits = [r for r in page.search_for(args.end_marker) if r.height > size]
            if hits:
                end_page = i
                print(f"main text ends on page {i + 1} ('{args.end_marker}' heading)")
                break
        if args.page_limit and end_page + 1 > args.page_limit:
            hits = [r for r in doc[end_page].search_for(args.end_marker) if r.height > size]
            first = min(l[0] for l in page_lines(doc[end_page], size)) if page_lines(doc[end_page], size) else 0
            if not (end_page == args.page_limit and hits and hits[0].y0 <= first + 5):
                problems += 1
                print(f"  main text exceeds the {args.page_limit}-page limit")

    # Text-block bottom: the lowest body line seen on full pages.
    texts = ([l for l in page_lines(p, size) if any(c.isalpha() for c in l[4])] for p in doc)
    texts = list(texts)
    tops = sorted(min(l[0] for l in ls) for ls in texts if ls)
    block_top = tops[int(len(tops) * 0.1)] if tops else 0
    bottoms = sorted(max(l[1] for l in ls) for ls in texts if ls)
    block_bottom = bottoms[int(len(bottoms) * 0.9)] if bottoms else 0
    footer = block_bottom + 2 * size
    line_height = 1.2 * size

    if args.end_marker and args.page_limit and end_page < args.page_limit:
        page = doc[end_page]
        lines = page_lines(page, size)
        hits = [r for r in page.search_for(args.end_marker) if r.height > size]
        if hits and lines:
            two = len(columns(page, lines)) == 2
            full = (block_bottom - min(l[0] for l in lines)) / line_height
            room = (block_bottom - hits[0].y0) / line_height
            room += full * (two and hits[0].x0 < page.rect.width / 2 - 5)
            room += full * (1 + two) * (args.page_limit - end_page - 1)
            print(f"about {max(0, int(room))} lines left before the page limit")

    abstract = min((r.y0 for r in doc[0].search_for("Abstract")), default=0)
    for number, page in enumerate(doc):
        lines = page_lines(page, size)
        for index, col in enumerate(columns(page, lines)):
            col = merge_rows(col)
            if len(col) < 3:
                continue
            left = sorted(l[2] for l in col)[len(col) // 4]
            right = sorted(l[3] for l in col)[-(len(col) // 4) - 1]
            width = right - left
            y0, y1, x0, x1, text, bold, mono = min(col)
            if y0 < block_top + line_height / 2 and x0 < left + 8 and x1 < right - 10 and not (bold or mono) and any(c.isalpha() for c in text):
                problems += 1
                print(f"  last line of a paragraph alone at the top, page {number + 1} column {index + 1}: {text!r}")
            for y0, y1, x0, x1, text, bold, mono in col:
                if bold or mono or x0 > left + 8 or not any(c.isalpha() for c in text):
                    continue
                if abs((x0 + x1) / 2 - (left + right) / 2) < 2 and x1 < right - 10:
                    continue  # centred: an equation or a caption line
                if number == 0 and y1 < abstract:
                    continue  # title and authors
                if text.rstrip().endswith(":") or re.match(r"\d+:\s", text):
                    continue
                if re.search(r"\d+(\.\d+)+\s*$", text) or re.match(r"([A-Z]|\d+)(\.\d+)+\s", text):
                    continue  # numbered heading
                if is_short(text, (x1 - x0) / width, args.short):
                    problems += 1
                    print(f"  short last line, page {number + 1} column {index + 1}: {text!r}")
            if number < end_page:
                gap = block_bottom - content_bottom(page, left - 2, right + 2, footer)
                if gap > args.gap * line_height:
                    problems += 1
                    print(f"  column gap, page {number + 1} column {index + 1}: "
                          f"{gap / line_height:.1f} lines empty at the bottom")

    for number, kind, text in float_text(doc, size, args.short):
        problems += 1
        print(f"  short last line, page {number} {kind}: {text!r}")

    print(f"{problems} problems")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
