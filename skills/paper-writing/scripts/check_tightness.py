#!/usr/bin/env python3
"""How full each column of a LaTeX paper really is.

TeX makes every column end at the same height by stretching the space between
paragraphs, around headings and around floats. A column can therefore look
full although one or more lines would still fit, and the PDF does not show it.
TeX's own record does: this script builds a temporary copy of the paper with
page tracing on, and reports for each column how much space was stretched or
left empty, in lines of body text, and where.

The paper's own folder is not changed. The copy is built with tectonic or
latexmk, whichever is found (or --engine).

Usage:
    python3 check_tightness.py main.tex [--pages 8] [--loose 1.0] [--all]

--pages limits the report to the main text. Exit status is 1 if a column has
at least --loose lines of such space.
"""

import argparse
import collections
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

TRACE = (r"\tracingoutput=1 \showboxdepth=8 \showboxbreadth=10000 "
         r"\AtBeginDocument{\typeout{COLUMN \the\columnwidth\space LINE \the\baselineskip\space"
         r" HEIGHT \the\textheight}}")
BUILD = {"tectonic": ["tectonic", "--keep-logs"],
         "latexmk": ["latexmk", "-pdf", "-interaction=nonstopmode"]}
BOX = re.compile(r"(\.+)\\vbox\((\d+\.\d+)\+[\d.]+\)x(\d+\.\d+)(?:, glue set (- )?([\d.]+)(fil+)?)?")
GLUE = re.compile(r"\.+\\glue(?:\(\\?(.*?)\))? -?[\d.]+(?: plus (-?[\d.]+)(fil+)?)?")
NAMES = {"parskip": "between paragraphs", "": "around headings, floats and lists"}


def columns(log):
    """Yield (page, column, stretched lines, {where: lines}) from a log with page tracing."""
    column, line, height = map(float, re.search(
        r"COLUMN ([\d.]+)pt LINE ([\d.]+)pt.*HEIGHT ([\d.]+)pt", log).groups())
    rows, page, inside, found = log.split("\n"), 0, 0, []
    for i, row in enumerate(rows):
        if m := re.match(r"Completed box being shipped out \[(\d+)", row):
            page, inside = int(m[1]), 0
        m = BOX.match(row)
        if i < inside:
            continue  # a float within the column
        if not (page and m and abs(float(m[3]) - column) < 0.1 and float(m[2]) > 0.3 * height):
            continue
        depth, order, plus, texts = len(m[1]), m[6] or "", collections.Counter(), 0
        for end, child in enumerate(rows[i + 1:], i + 1):
            dots = len(child) - len(child.lstrip("."))
            if not child.strip() or 0 < dots <= depth:
                break  # no dots: the rest of a long line that TeX broke
            if dots == depth + 1:
                texts += child.lstrip(".").startswith(("\\hbox", "\\vbox"))
                g = GLUE.match(child)
                if g and g[2] and (g[3] or "") == order:
                    plus["parskip" if g[1] == "parskip" else ""] += float(g[2])
        if texts < 2:
            continue  # a wrapper around the column itself
        inside = end
        ratio = 0 if m[4] else float(m[5] or 0) / line
        found.append((page, float(m[2]), {k: ratio * v for k, v in plus.items()}))
    count = collections.Counter()
    for page, size, where in found:
        if size > 0.98 * max(s for p, s, _ in found if p == page):  # a shorter box is a float of its own
            count[page] += 1
            yield page, count[page], sum(where.values()), where


def build(tex, engine):
    with tempfile.TemporaryDirectory() as tmp:
        folder = pathlib.Path(tmp) / "paper"
        shutil.copytree(tex.parent, folder, ignore=shutil.ignore_patterns(".git", "*.log", "*.aux", "*.fls", "*.fdb_latexmk"))
        copy = folder / tex.name
        text = copy.read_text(encoding="utf-8")
        if "\\begin{document}" not in text:
            sys.exit(f"{tex} has no \\begin{{document}}: give the main file")
        copy.write_text(text.replace("\\begin{document}", TRACE + "\n\\begin{document}", 1), encoding="utf-8")
        run = subprocess.run([*BUILD[engine], copy.name], cwd=folder, capture_output=True, text=True, errors="replace", check=False)
        log = copy.with_suffix(".log")
        if run.returncode or not log.exists():
            sys.exit(f"{engine} could not build the copy:\n{(run.stdout + run.stderr)[-1500:]}")
        return log.read_text(encoding="utf-8", errors="replace")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tex", type=pathlib.Path, help="the main .tex file")
    ap.add_argument("--pages", type=int, help="report only the first N pages")
    ap.add_argument("--loose", type=float, default=1.0, help="lines of space from which a column counts as loose")
    ap.add_argument("--all", action="store_true", help="show every column")
    ap.add_argument("--engine", choices=BUILD)
    args = ap.parse_args()
    engine = args.engine or next((e for e in BUILD if shutil.which(e)), None)
    if not engine:
        sys.exit("neither tectonic nor latexmk found")
    loose = 0
    for page, column, lines, where in columns(build(args.tex.resolve(), engine)):
        if args.pages and page > args.pages:
            break
        bad = lines >= args.loose
        loose += bad
        if bad or args.all:
            detail = ", ".join(f"{NAMES[k]} {v:.1f}" for k, v in where.items() if v >= 0.05)
            print(f"  {'loose' if bad else 'full '} page {page} column {column}: {lines:.1f} lines of stretched or empty space"
                  + (f" ({detail})" if detail else ""))
    print(f"{loose} loose columns")
    sys.exit(1 if loose else 0)


if __name__ == "__main__":
    main()
