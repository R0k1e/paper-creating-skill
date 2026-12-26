#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["pymupdf", "playwright"]
# ///
"""Print slides or a poster to PDF and check them.

    uv run make_pages.py talk.html --out talk.pdf [--sheet sheet.png] [--notes talk.txt] [--minutes 10]
    uv run make_pages.py poster.html --out poster.pdf [--sheet poster.png]
    uv run make_pages.py --svg figs/*.pdf --out folder        figures of the paper as SVG, to be used in the page

The page holds one <section> for each slide or poster, its size set by `@page { size: ... }`, a heading,
and in <aside> what is said. Slides with class="backup" are not counted in the time.
--numbers numbers.tex fills {{Name}} from the \\newcommand{\\Name}{...} of the paper; may be repeated.

A fault, with exit status 1: text below 18 pt on a slide or 24 pt on a poster (--smallest), something
that leaves the page, text printed over other text, a section without heading, speech that is longer than --minutes. Text inside pictures is not seen. The titles are printed in a row: read them as a story.
Needs Chrome or Chromium.
"""

import argparse
import pathlib
import re
import sys

import pymupdf

LOOK = """() => [...document.querySelectorAll("section")].map(s => {
  const box = s.getBoundingClientRect(), out = [], said = s.querySelector("aside"), head = s.querySelector("h1, h2");
  for (const e of s.querySelectorAll("*")) {
    if (e.closest("aside") || (e.ownerSVGElement && !e.getBBox)) continue;
    const r = e.getBoundingClientRect();
    if (!r.width || !r.height) continue;
    const name = (e.textContent || e.getAttribute("src") || e.tagName).trim().replace(/\\s+/g, " ").slice(0, 50);
    if (r.left < box.left - 2 || r.top < box.top - 2 || r.right > box.right + 2 || r.bottom > box.bottom + 2) out.push(name);
    else if (getComputedStyle(e).overflow === "hidden" && (e.scrollWidth > e.clientWidth + 2 || e.scrollHeight > e.clientHeight + 2)) out.push(name);
  }
  return {title: head ? head.innerText.replace(/\\s+/g, " ").trim() : "", said: said ? said.textContent.replace(/\\s+/g, " ").trim() : "",
          backup: s.classList.contains("backup"), out: [...new Set(out)],
          broken: [...s.querySelectorAll("img")].filter(i => !i.naturalWidth).map(i => i.getAttribute("src"))};
})"""


def fill(text, source):
    """Put the paper's numbers in the place of {{Name}}."""
    known = dict(re.findall(r"\\newcommand\{?\\(\w+)\}?\{(.*)\}", source)) if source else {}
    missing = [n for n in dict.fromkeys(re.findall(r"\{\{(\w+)\}\}", text)) if n not in known]
    if missing:
        raise SystemExit("not among the numbers of the paper: " + ", ".join(missing))
    plain = {n: re.sub(r"\\([%&#_])", r"\1", v).replace("$-$", "−").replace("{,}", ",").replace("$", "") for n, v in known.items()}
    return re.sub(r"\{\{(\w+)\}\}", lambda m: plain[m[1]], text)


def minutes(text):
    """How long it takes to say: 130 words of English or 230 characters of Chinese a minute."""
    signs = len(re.findall(r"[\u3400-\u9fff]", text))
    return signs / 230 + len(re.findall(r"[^\W_\u3400-\u9fff][\w'’-]*", re.sub(r"[\u3400-\u9fff]", " ", text))) / 130


def over(page) -> list:
    """Lines of text that lie on one another."""
    lines = [(pymupdf.Rect(s["bbox"]), s["text"].strip())
             for b in page.get_text("dict")["blocks"] for x in b.get("lines", []) for s in x["spans"]]
    lines = [(box, text) for box, text in lines if text]
    out = []
    for n, (a, one) in enumerate(lines):
        for b, two in lines[n + 1:]:
            both = a & b
            if not both.is_empty and both.width > 3 and both.height > .4 * min(a.height, b.height):
                out.append(f"{one[:40]!r} and {two[:40]!r}")
    return out


def small(page, smallest):
    """{size: some text} for text below the smallest size, as printed."""
    out = {}
    for block in page.get_text("dict")["blocks"]:
        for line in block.get("lines", []):
            for span in line["spans"]:
                if span["text"].strip() and span["size"] < smallest - 0.3:
                    out.setdefault(round(span["size"]), span["text"].strip()[:50])
    return out


def sheet(doc, pages, columns=4):
    """Some pages side by side, as a PNG."""
    wide, gap = 480, 12
    high = wide * doc[0].rect.height / doc[0].rect.width
    page = pymupdf.open().new_page(width=columns * (wide + gap) + gap, height=-(-len(pages) // columns) * (high + gap) + gap)
    page.draw_rect(page.rect, color=None, fill=(0.8, 0.82, 0.84))
    for place, n in enumerate(pages):
        x, y = gap + place % columns * (wide + gap), gap + place // columns * (high + gap)
        page.draw_rect(pymupdf.Rect(x, y, x + wide, y + high), color=None, fill=(1, 1, 1))
        page.show_pdf_page(pymupdf.Rect(x, y, x + wide, y + high), doc, n)
    return page.get_pixmap(dpi=96).tobytes()


def single(page, width):
    """One page as a PNG of this width."""
    return page.get_pixmap(matrix=pymupdf.Matrix(width / page.rect.width, width / page.rect.width)).tobytes()


def printed(source, out):
    """Print the page; returns what each section holds."""
    from playwright.sync_api import Error, sync_playwright

    with sync_playwright() as p:
        try:
            browser = p.chromium.launch(channel="chrome")
        except Error:
            browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(source.resolve().as_uri())
        page.emulate_media(media="print")
        page.evaluate("document.fonts.ready")
        found = page.evaluate(LOOK)
        page.pdf(path=str(out), prefer_css_page_size=True, print_background=True)
        browser.close()
    return found


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("page", type=pathlib.Path, nargs="?")
    ap.add_argument("--svg", type=pathlib.Path, nargs="+")
    ap.add_argument("--out", type=pathlib.Path, required=True)
    ap.add_argument("--sheet", type=pathlib.Path)
    ap.add_argument("--notes", type=pathlib.Path)
    ap.add_argument("--numbers", type=pathlib.Path, action="append", default=[])
    ap.add_argument("--minutes", type=float)
    ap.add_argument("--smallest", type=float)
    args = ap.parse_args()
    if args.svg:
        args.out.mkdir(parents=True, exist_ok=True)
        for figure in args.svg:
            (args.out / f"{figure.stem}.svg").write_text(pymupdf.open(figure)[0].get_svg_image(), encoding="utf-8")
        return 0
    if not args.page:
        ap.error("give a page, or figures with --svg")
    copy = args.page.with_name(f".{args.page.stem}.filled.html")  # beside the page, so that its pictures are found
    copy.write_text(fill(args.page.read_text(encoding="utf-8"), "\n".join(n.read_text(encoding="utf-8") for n in args.numbers)), encoding="utf-8")
    try:
        found = printed(copy, args.out)
    finally:
        copy.unlink()
    doc, faults = pymupdf.open(args.out), []
    if not found:
        raise SystemExit("the page holds no <section>")
    if len(doc) != len(found):
        faults.append(f"{len(found)} sections became {len(doc)} pages: do section and @page have the same size?")
    poster = doc[0].rect.width > 1440 or doc[0].rect.height > 1440
    smallest = args.smallest or (24 if poster else 18)
    for n, one in enumerate(found, 1):
        print(f"{n:3} {'(backup) ' if one['backup'] else ''}{one['title']}")
        faults += [f"{n}: leaves the page: {x}" for x in one["out"]] + [f"{n}: picture not found: {x}" for x in one["broken"]]
        if not one["title"]:
            faults.append(f"{n}: no heading")
        if n <= len(doc):
            faults += [f"{n}: on top of each other: {x}" for x in over(doc[n - 1])]
            faults += [f"{n}: {size} pt, smaller than {smallest:g}: {text}" for size, text in sorted(small(doc[n - 1], smallest).items())]
    said = sum(minutes(x["said"]) for x in found if not x["backup"])
    words = [len(page.get_text().split()) for page in doc]
    print(f"{len(doc)} pages, at most {max(words)} words on one" + (f", {said:.1f} minutes of speech" if said else ""))
    if args.minutes and said > args.minutes:
        faults.append(f"{said:.1f} minutes of speech for {args.minutes:g}")
    if args.notes:
        args.notes.write_text("\n\n".join(f"{n}. {x['title']}\n{x['said']}" for n, x in enumerate(found, 1)) + "\n", encoding="utf-8")
    if args.sheet:
        args.sheet.write_bytes(single(doc[0], 1600) if len(doc) == 1 else sheet(doc, range(len(doc))))
    print("\n".join(f"FAULT {x}" for x in faults) or "ok")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
