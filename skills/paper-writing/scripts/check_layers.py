#!/usr/bin/env python3
"""Mechanical checks on what the top layers hold.

usage: check_layers.py ABSTRACT.tex INTRODUCTION.tex [--max-words 200]

Prints one line per problem and exits non-zero if any is found. It checks
form only: whether a layer sits at the right level of abstraction is judged
by the layered reading in the skill's Review section.
"""
import argparse
import pathlib
import re
import sys


def strip(tex: str) -> str:
    tex = re.sub(r"(?<!\\)%.*", "", tex)
    tex = re.sub(r"\\footnote\{[^{}]*(\{[^{}]*\}[^{}]*)*\}", "", tex)
    tex = re.sub(r"\\(begin|end)\{[^}]*\}(\[[^\]]*\])?", " ", tex)
    tex = re.sub(r"\\(label|input|section|vspace)\*?\{[^}]*\}", " ", tex)
    return tex


def plain(tex: str) -> str:
    tex = re.sub(r"\\cite[a-z]*\{[^}]*\}", "", tex)
    tex = re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?", " ", tex)
    return re.sub(r"[{}~]", " ", tex)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("abstract")
    ap.add_argument("introduction")
    ap.add_argument("--max-words", type=int, default=200)
    args = ap.parse_args()
    problems = []

    a = strip(pathlib.Path(args.abstract).read_text())
    words = len(plain(a).split())
    if words > args.max_words:
        problems.append(f"abstract: {words} words (aim for at most {args.max_words})")
    numbers = re.findall(r"(?<![A-Za-z\-])\d[\d,.]*%?", plain(a))
    if len(numbers) > 2:
        problems.append(f"abstract: {len(numbers)} numbers ({', '.join(numbers)}); keep one or two")
    if re.search(r"\$[^$]+\$|\\\(|\\\[", a):
        problems.append("abstract: contains mathematics")
    if re.search(r"\\cite", a):
        problems.append("abstract: contains a citation")
    for m in re.finditer(r"\(([^()]{1,80})\)", plain(a)):
        problems.append(f"abstract: parenthesis '({m.group(1).strip()})'")
    for m in re.finditer(r"\\emph\{([^}]*)\}|\\textit\{([^}]*)\}", a):
        problems.append(f"abstract: coined or emphasised term '{m.group(1) or m.group(2)}'")

    i = strip(pathlib.Path(args.introduction).read_text())
    for m in re.finditer(r"\$([^$]+)\$", i):
        problems.append(f"introduction: mathematics '${m.group(1)}$'")
    if re.search(r"\\begin\{equation|\\\[", pathlib.Path(args.introduction).read_text()):
        problems.append("introduction: contains a displayed equation")
    seen = set()
    for m in re.finditer(r"\\emph\{([^}]*)\}", i):
        t = m.group(1).lower()
        if t in seen:
            problems.append(f"introduction: '{m.group(1)}' set in italics twice")
        seen.add(t)

    for line in problems:
        print(line)
    print(f"{len(problems)} problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
