#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["pymupdf", "pillow"]
# ///
"""Build the figures of a folder, check them, and show the whole set on one sheet.

    uv run build_figures.py figs/src --sheet /tmp/set.png --squint /tmp/blurred.png

Every .html file is printed to PDF with Chrome or Chromium, and every .tex file
with a \\documentclass is compiled with tectonic (or xelatex). The PDFs
go to the folder above (or --out). All PDFs there, plots included, are then
checked: text smaller than 6.5 pt or cut off at the edge, more than one text
typeface in the set, raster images. Sizes are those of the file, so they hold if the figure is included without scaling.

The sheet shows all figures at the same scale as they are printed. Look at it
after every change. Exit status is 1 if a figure fails to build or a problem
is found.
"""

import argparse
import collections
import concurrent.futures
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

import pymupdf
from PIL import Image, ImageFilter

MATH = re.compile(r"math|symbol|^cm(mi|sy|ex|r)|^(lm|msam|msbm|stix)", re.IGNORECASE)


CHROME = [shutil.which(n) for n in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "chrome")] + [
    p for p in ("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "/Applications/Chromium.app/Contents/MacOS/Chromium",
                "C:/Program Files/Google/Chrome/Application/chrome.exe") if pathlib.Path(p).exists()]


def build(source, out):
    """Compile one source in a temporary folder and copy its PDF; returns what went wrong, or None."""
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        pdf = pathlib.Path(tmp) / f"{source.stem}.pdf"
        if source.suffix == ".html":
            browser = next(filter(None, CHROME), None)
            if not browser:
                return f"{source.name}: needs Chrome or Chromium"
            command = [browser, "--headless=new", "--disable-gpu", f"--user-data-dir={tmp}/profile", "--allow-file-access-from-files",
                       "--virtual-time-budget=3000", "--no-pdf-header-footer", f"--print-to-pdf={pdf}", source.as_uri()]
        elif engine := shutil.which("tectonic"):
            command = [engine, "--outdir", tmp, source.name]
        elif shutil.which("xelatex"):
            command = ["xelatex", "-interaction=nonstopmode", "-halt-on-error", f"-output-directory={tmp}", source.name]
        else:
            return f"{source.name}: needs tectonic or xelatex"
        try:
            run = subprocess.run(command, cwd=source.parent, capture_output=True, text=True, errors="replace", check=False, timeout=90)
        except subprocess.TimeoutExpired:
            return f"{source.name} does not build: no answer in 90 s"
        if run.returncode or not pdf.exists():
            errors = [line for line in (run.stdout + run.stderr).splitlines() if line.startswith(("!", "error"))]
            return f"{source.name} does not build: {' / '.join(errors[:3]) or 'see its log'}"
        if len(pymupdf.open(pdf)) > 1:
            return f"{source.name} runs over one page: is fit.js loaded?"
        shutil.copyfile(pdf, out / pdf.name)
    return None


def family(font):
    return re.split(r"[-,]", font.split("+")[-1])[0]


def check(pdf):
    page = pymupdf.open(pdf)[0]
    small, cut, fonts = {}, [], collections.Counter()
    everything = pymupdf.TEXTFLAGS_DICT & ~pymupdf.TEXT_MEDIABOX_CLIP & ~pymupdf.TEXT_PRESERVE_IMAGES
    for block in page.get_text("dict", flags=everything, clip=pymupdf.INFINITE_RECT())["blocks"]:
        for line in block.get("lines", []):
            for span in line["spans"]:
                if span["text"].strip() and (span["bbox"][0] < page.rect.x0 - 0.5 or span["bbox"][2] > page.rect.x1 + 0.5):
                    cut.append(span["text"].strip())
                if not span["text"].strip() or MATH.search(family(span["font"])):
                    continue
                fonts[family(span["font"])] += len(span["text"])
                if span["size"] < 6.5:
                    small[span["text"].strip()] = span["size"]
    problems = [f"text of {min(small.values()):.1f} pt: {', '.join(list(small)[:4])}"] if small else []
    if cut:
        problems.append(f"text runs over the edge: {', '.join(cut[:4])}")
    if page.get_images():
        problems.append("contains a raster image")
    return page.rect, fonts, problems


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("folder", type=pathlib.Path, help="folder with the .html or .tex sources")
    ap.add_argument("--out", type=pathlib.Path, help="where the PDFs go (default: the folder above)")
    ap.add_argument("--sheet", help="PNG with the whole set at one scale")
    ap.add_argument("--squint", help="PNG of the same sheet, blurred until no word can be read")
    args = ap.parse_args()
    folder = args.folder.resolve()
    out = (args.out or folder.parent).resolve()
    out.mkdir(parents=True, exist_ok=True)
    sources = sorted(folder.glob("*.html")) + [t for t in sorted(folder.glob("*.tex")) if "\\documentclass" in t.read_text(encoding="utf-8")]
    with concurrent.futures.ThreadPoolExecutor(4) as pool:
        problems = [p for p in pool.map(lambda t: build(t, out), sources) if p]
    fonts, sizes = collections.defaultdict(list), {}
    for pdf in sorted(out.glob("*.pdf")):
        rect, used, found = check(pdf)
        sizes[pdf] = rect
        problems += [f"{pdf.name}: {p}" for p in found]
        for name in used:
            fonts[name].append(pdf.name)
        print(f"  {pdf.name}: {rect.width / 72 * 2.54:.1f} x {rect.height / 72 * 2.54:.1f} cm")
    if len(fonts) > 1:
        problems.append("several typefaces: " + "; ".join(f"{n} ({', '.join(files)})" for n, files in fonts.items()))
    if (args.sheet or args.squint) and sizes:
        x = y = 12
        row, places, width = 0, [], max(500, *(r.width + 24 for r in sizes.values()))
        for pdf, rect in sizes.items():
            if x + rect.width > width - 12:
                x, y, row = 12, y + row + 30, 0
            places.append((pdf, x, y + 10, rect))
            x, row = x + rect.width + 24, max(row, rect.height)
        page = pymupdf.open().new_page(width=width, height=y + row + 24)
        for pdf, x, y, rect in places:
            page.insert_text((x, y - 4), pdf.stem, fontsize=7, color=(.5, .5, .5))
            page.show_pdf_page(pymupdf.Rect(x, y, x + rect.width, y + rect.height), pymupdf.open(pdf))
        if args.sheet:
            page.get_pixmap(dpi=170).save(args.sheet)
            print(f"the set is drawn in {args.sheet}")
        if args.squint:
            sheet = page.get_pixmap(dpi=170)
            image = Image.frombytes("RGB", (sheet.width, sheet.height), sheet.samples)
            image.filter(ImageFilter.GaussianBlur(9)).save(args.squint)  # about 4 pt: words go, shapes stay
            print(f"blurred in {args.squint}: is the main line of each figure still there?")
    for p in problems:
        print(f"  problem: {p}")
    print(f"{len(problems)} problems")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
