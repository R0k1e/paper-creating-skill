#!/usr/bin/env python3
"""Check that a paper uses its venue's template as the venue published it.

    check_template.py main.tex --official FOLDER [--loads "[review]{style}"]

FOLDER holds the template as downloaded from the venue, for this year. Nothing in this
script belongs to one venue. It reports:
- style files (.sty, .cls, .bst) of the paper that differ from the official ones, and a
  paper that loads none of them;
- a document class or class options that no official example uses;
- settings that change every page or every element of a kind: margins, line spacing,
  type size, space around all floats, headings or captions (in main.tex and what it inputs);
- with --loads, a missing option, such as the one for an anonymous submission.
A setting on one element, like the column spacing of one table, is not reported.
"""

import argparse
import pathlib
import re
import sys

LENGTHS = (r"textwidth|textheight|columnsep|columnwidth|linewidth|hsize|vsize|topmargin|oddsidemargin|evensidemargin|headheight|headsep|footskip|"
           r"parskip|parindent|baselineskip|floatsep|textfloatsep|intextsep|dblfloatsep|dbltextfloatsep|abovecaptionskip|belowcaptionskip|"
           r"abovedisplayskip|belowdisplayskip|bibsep|paperwidth|paperheight")
GLOBAL = [
    (r"\\(?:setlength|addtolength)\s*\{?\s*\\(?:" + LENGTHS + r")\b", "a page-wide length"),
    (r"(?m)^\s*\\(?:" + LENGTHS + r")\s*=?\s*-?[\d.]+\s*(?:pt|in|cm|mm|em|ex)", "a page-wide length"),
    (r"\\(?:linespread|setstretch|singlespacing|onehalfspacing|doublespacing)\b", "line spacing"),
    (r"\\renewcommand\*?\s*\{?\s*\\(?:baselinestretch|normalsize|small|footnotesize|section|subsection|paragraph|maketitle|floatpagefraction)\b", "a command of the template"),
    (r"\\(?:titlespacing|titleformat|captionsetup|geometry|newgeometry|setlist)\b", "the style of every element of a kind"),
    (r"\\usepackage\s*(?:\[[^\]]*\])?\s*\{[^}]*\b(?:geometry|savetrees|fullpage|titlesec|setspace|a4wide|parskip)\b[^}]*\}", "a package that changes the layout"),
]


def clean(text):
    return re.sub(r"(?<!\\)%.*", "", text)


def sources(path, root, seen):
    """main.tex and the files it inputs, as (name, text without comments)."""
    if path in seen or not path.exists():
        return
    seen.add(path)
    text = clean(path.read_text(encoding="utf-8", errors="replace"))
    yield path.name, text
    for name in re.findall(r"\\(?:input|include|subfile)\s*\{([^}]+)\}", text):
        yield from sources((root / name).with_suffix(".tex") if not name.endswith(".tex") else root / name, root, seen)


def scoped(text, start):
    """Whether the setting stands inside an environment or group of the text, so that it ends with it."""
    body = text.find(r"\begin{document}")
    before = text[max(body, 0):start]
    return (body < 0 or start > body) and len(re.findall(r"\\begin\{(?!document)", before)) > len(re.findall(r"\\end\{", before))


def lines(path):
    return path.read_bytes().replace(b"\r\n", b"\n").rstrip()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("main", type=pathlib.Path)
    ap.add_argument("--official", type=pathlib.Path, required=True)
    ap.add_argument("--loads", action="append", default=[], metavar="TEXT")
    args = ap.parse_args()
    if not args.official.is_dir():
        sys.exit(f"no folder {args.official}: download the template of the venue")
    kinds = (".sty", ".cls", ".bst")
    official = {p.name: p for p in args.official.rglob("*") if p.suffix in kinds}
    if not official:
        sys.exit(f"{args.official} holds no style file")
    root, found = args.main.parent, []
    texts = list(sources(args.main, root, set()))
    whole = "\n".join(t for _, t in texts)

    loaded = {n.strip() for x in re.findall(r"\\(?:usepackage|documentclass|bibliographystyle)\s*(?:\[[^\]]*\])?\s*\{([^}]+)\}", whole) for n in x.split(",")}
    if not any(pathlib.Path(n).stem in {pathlib.Path(x).name for x in loaded} for n in official if not n.endswith(".bst")):
        found.append(f"loads none of the official styles: {', '.join(sorted(official))}")
    found += [f"{p.relative_to(root)} differs from the official file" for p in sorted(root.rglob("*"))
              if p.name in official and p.resolve() != official[p.name].resolve() and args.official.resolve() not in p.resolve().parents
              and lines(p) != lines(official[p.name])]

    def document(text):
        hit = re.search(r"\\documentclass\s*(?:\[([^\]]*)\])?\s*\{([^}]+)\}", clean(text))
        return hit and (hit[2].strip(), tuple(sorted(o.strip() for o in (hit[1] or "").split(",") if o.strip())))

    examples = {document(p.read_text(encoding="utf-8", errors="replace")) for p in args.official.rglob("*.tex")} - {None}
    if examples and document(whole) not in examples:
        found.append(f"document class {document(whole)} is not that of an official example: {sorted(examples)}")
    for name, text in texts:
        for pattern, what in GLOBAL:
            found += [f"{name}:{text[:m.start()].count(chr(10)) + 1}: changes {what}: {m[0].strip()}"
                      for m in re.finditer(pattern, text) if not scoped(text, m.start())]
    flat = re.sub(r"\s+", "", whole)
    found += [f"does not load {x}" for x in args.loads if re.sub(r"\s+", "", x) not in flat]
    print(*(found or ["the template is as published"]), sep="\n")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
