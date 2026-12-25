#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["pymupdf"]
# ///
"""Find open-source icons and add them to a paper as vector PDFs.

Icons come from Iconify, which serves over 200 open sets through one address.
Only the search words and icon names are sent.

    uv run icons.py search robot document --sheet /tmp/icons.png
    uv run icons.py get fluent-emoji-flat:robot --as agent --out figs/icons
    uv run icons.py get tabler:database --as store --color 092034 --out figs/icons
    uv run icons.py get fluent-emoji-flat:robot --as agent-b --swap f8312f=3998c9 --out figs/icons

`search` looks in good default sets (--set to choose others) and, with
--sheet, draws all candidates on one image to choose from by eye. `get` writes
NAME.svg and NAME.pdf and records source and licence in SOURCES.md. --color
sets the colour of a one-colour line icon; --swap replaces one colour of a
coloured icon. Sets whose licence does not allow free reuse are refused, and
a licence that asks for credit is pointed out.
"""

import argparse
import json
import pathlib
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

import pymupdf

API = "https://api.iconify.design"
SETS = ["fluent-emoji-flat", "noto", "twemoji", "tabler", "lucide"]  # coloured emoji, then line icons
FREE = ("MIT", "Apache-2.0", "ISC", "CC0-1.0", "OFL-1.1", "Unlicense", "BSD-3-Clause")
CREDIT = ("CC-BY-4.0", "CC-BY-3.0")


def fetch(path):
    request = urllib.request.Request(API + path, headers={"User-Agent": "paper-figures/1.0"})
    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            return response.read().decode("utf-8")
    except (urllib.error.URLError, TimeoutError) as err:
        sys.exit(f"{API}{path}: {err}")


def to_pdf(svg):
    return pymupdf.open("pdf", pymupdf.open("svg", svg.encode()).convert_to_pdf())


def search(args):
    rows = []
    for word in args.words:
        q = urllib.parse.urlencode({"query": word, "prefixes": ",".join(args.set or SETS), "limit": max(32, args.limit * 8)})
        found = json.loads(fetch(f"/search?{q}"))
        names, taken = [], {}
        for name in found["icons"]:  # a few from each set
            prefix = name.split(":")[0]
            taken[prefix] = taken.get(prefix, 0) + 1
            if taken[prefix] <= args.limit:
                names.append(name)
        for name in names:
            licence = found["collections"][name.split(":")[0]]["license"]["spdx"]
            print(f"  {word}: {name}  ({licence})")
        rows.append((word, names))
    if args.sheet:
        width = 90
        sheet = pymupdf.open()
        page = sheet.new_page(width=70 + width * max((len(n) for _, n in rows), default=1), height=80 * len(rows) + 10)
        for y, (word, names) in enumerate(rows):
            page.insert_text((6, 80 * y + 38), word, fontsize=10)
            for x, name in enumerate(names):
                left, top = 70 + x * width, 80 * y + 8
                svg = fetch(f"/{name.replace(':', '/')}.svg?height=64")
                page.show_pdf_page(pymupdf.Rect(left + 21, top, left + 69, top + 48), to_pdf(svg))
                prefix, icon = name.split(":")
                page.insert_text((left, top + 58), prefix[:19], fontsize=6, color=(.4, .4, .4))
                page.insert_text((left, top + 66), icon[:24], fontsize=6)
        page.get_pixmap(dpi=160).save(args.sheet)
        print(f"candidates drawn in {args.sheet}")


def get(args):
    prefix, _, icon = args.name.partition(":")
    info = json.loads(fetch(f"/collections?prefixes={prefix}")).get(prefix)
    if not info or not icon:
        sys.exit(f"{args.name}: write it as set:icon, as printed by search")
    licence = info["license"].get("spdx", "unknown")
    if licence not in FREE + CREDIT:
        sys.exit(f"{prefix} is under {licence}: choose a set with a permissive licence")
    svg = fetch(f"/{prefix}/{icon}.svg?" + urllib.parse.urlencode({"height": 64, **({"color": f"#{args.color.lstrip('#')}"} if args.color else {})}))
    if not svg.lstrip().startswith("<svg"):
        sys.exit(f"{args.name} not found")
    for pair in args.swap or []:
        old, new = (c.lstrip("#").lower() for c in pair.split("="))
        svg, count = re.subn(f"#{old}(?![0-9a-f])", f"#{new}", svg, flags=re.IGNORECASE)
        if not count:
            colours = sorted({c.lower() for c in re.findall(r"#[0-9a-fA-F]{3,6}\b", svg)})
            sys.exit(f"{args.name} has no colour #{old}; it uses {', '.join(colours)}")
    args.out.mkdir(parents=True, exist_ok=True)
    name = args.save or icon
    (args.out / f"{name}.svg").write_text(svg, encoding="utf-8")
    pdf = to_pdf(svg)
    if pdf[0].get_images():
        print(f"warning: {args.name} uses effects that do not stay vector; a flat set is safer")
    pdf.save(args.out / f"{name}.pdf")
    sources = args.out / "SOURCES.md"
    lines = sources.read_text(encoding="utf-8").splitlines() if sources.exists() else ["| File | Icon | Set | Licence |", "| --- | --- | --- | --- |"]
    changed = ", recoloured" if args.swap or args.color else ""
    lines = [line for line in lines if not line.startswith(f"| {name} |")]
    lines.append(f"| {name} | {args.name}{changed} | [{info['name']}]({info['author'].get('url', '')}) | {licence} |")
    sources.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"{args.out / name}.pdf  ({info['name']}, {licence})")
    if licence in CREDIT:
        print("  this licence asks for credit: name the set and its licence in the released figure sources")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(required=True)
    p = sub.add_parser("search")
    p.add_argument("words", nargs="+", help="one search per word; quote a phrase")
    p.add_argument("--set", action="append", help="Iconify set, repeatable")
    p.add_argument("--limit", type=int, default=2, help="candidates per word and set")
    p.add_argument("--sheet", help="PNG with all candidates")
    p.set_defaults(run=search)
    p = sub.add_parser("get")
    p.add_argument("name", help="set:icon")
    p.add_argument("--as", dest="save", help="file name, best the concept it stands for")
    p.add_argument("--out", type=pathlib.Path, default=pathlib.Path("figs/icons"))
    p.add_argument("--color", help="hex colour of a line icon")
    p.add_argument("--swap", action="append", metavar="OLD=NEW", help="replace one hex colour, repeatable")
    p.set_defaults(run=get)
    args = ap.parse_args()
    args.run(args)


if __name__ == "__main__":
    main()
