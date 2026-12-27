#!/usr/bin/env python3
"""Does every sentence of the paper rest on something, and does that still hold?

    check_claims.py LEDGER.json FILE.tex ... [--numbers numbers.tex] [--root DIR]
        what is not checked, not supported, or no longer true; exit 1 if there is any
    check_claims.py ... --list [K/N]      the sentences to check, as JSON (part K of N)
    check_claims.py ... --merge FILE      take over records written by a checker
    check_claims.py ... --prune           drop records of sentences that are gone

Sentences are taken from the text, the headings, the captions and the title. A record holds
the sentence's id and
    "kind"     result    what was found: a number, a comparison, "most", "never"
               setup     what was done or built
               cited     what another work does or finds
               argument  a definition, a reason, a reading, advice
               plain     says nothing that could be wrong: "We find:", "Results"
    "basis"    a list, with at least one entry unless the kind is plain. Each entry is one of
               "$ COMMAND => OUTPUT"   run from --root; must print OUTPUT, spaces aside
               "file: PATH ..."        the file, from --root, and what in it shows it
               "see: LABEL"            a table, figure or section of this paper that shows it
               "work: KEY, ..."        place or quote in the cited work
               "because: ..."          for an argument: what it follows from
    "verdict"  supported, or a sentence saying what is wrong

What the script holds to, whatever the record says:
  - a quantity typed by hand in a result ("52 of 58", "half", "three of four") needs a command.
    One that comes from a macro of --numbers is computed already;
  - a result rests on a command, a file or a label, a setup on a file, a citation on a work;
  - files and labels exist, commands print what they printed.
The id covers the words and the values of the macros: when either changes, the sentence is
listed again. Whether the basis bears the sentence is for a reader who did not write it.
The commands of the ledger are run: use it only on a ledger you trust.
"""

import argparse
import concurrent.futures
import hashlib
import json
import pathlib
import re
import subprocess
import sys

KINDS = {"result": ("$ ", "file: ", "see: "), "setup": ("file: ", "$ "), "cited": ("work: ",),
         "argument": ("because: ", "see: ", "work: ", "file: ", "$ "), "plain": ()}
CITE = re.compile(r"\\cite[a-zA-Z]*\*?(?:\[[^\]]*\])*\{([^}]*)\}")
END = re.compile(r"(?<=[.!?])(?:\}|'')*\s+(?=[A-Z\\`$])")
HEADING = re.compile(r"\\(?:title|(?:sub)*section|paragraph)\*?(?=\{)")
SKIP = ("tabular", "tabularx", "tikzpicture", "equation", "align", "verbatim", "lstlisting", "thebibliography")
WORDS = (r"half|halves|third|thirds|quarters?|fifths?|tenths?|twice|double[ds]?|triple[ds]?|both|none|all|every|never|always|most|"
         r"(?:one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve)")
COUNTED = re.compile(rf"(?<![\w.-])(?:\d[\d.,]*(?![\w-]*[A-Za-z])|(?i:{WORDS})(?![\w-]))")
NUMERIC = re.compile(r"(?i)\d|half|halves|third|quarter|fifth|tenth|twice|double|triple|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve")


def closing(text, start):
    """Index after the brace that closes the one at `start`."""
    depth = 0
    for i in range(start, len(text)):
        if text[i] in "{}" and text[i - 1] != "\\":
            depth += 1 if text[i] == "{" else -1
            if depth == 0:
                return i + 1
    return len(text)


def blank(text, a, b):
    return text[:a] + re.sub(r"[^\n]", " ", text[a:b]) + text[b:]


def sentences(path):
    """Yield (line, sentence) for the title, headings, captions and running text."""
    text = re.sub(r"(?<!\\)%.*", "", path.read_text(encoding="utf-8"))
    for name in SKIP:
        for m in reversed(list(re.finditer(rf"\\begin\{{{name}\*?\}}.*?\\end\{{{name}\*?\}}", text, re.DOTALL))):
            text = blank(text, *m.span())
    blocks = []
    for command in (re.compile(r"\\caption(?:\[[^\]]*\])?(?=\{)"), HEADING):
        while m := command.search(text):
            end = closing(text, m.end())
            blocks.append((m.end() + 1, text[m.end() + 1:end - 1]))
            text = blank(text, m.start(), end)
            text = text[:m.start()] + "\0" + text[m.start() + 1:]  # keeps the sentences on its two sides apart
    begin = text.find(r"\begin{document}")
    if begin >= 0:
        text = blank(text, 0, begin)
    text = re.sub(r"\\(?:label|input|include|includegraphics|bibliography|bibliographystyle|vspace|hspace|setlength|begin|end)\*?(?:\[[^\]]*\])?(?:\{[^}]*\})+(?:\[[^\]]*\])?",
                  lambda m: re.sub(r"[^\n]", " ", m.group()), text)
    at = 0
    for block in re.split(r"(\n\s*\n|\\item\b|\0)", text):
        blocks.append((at, block))
        at += len(block)
    whole = path.read_text(encoding="utf-8")
    for start, block in sorted(blocks):
        cursor = 0
        for piece in END.split(block):
            where = block.find(piece, cursor)
            cursor = where + len(piece)
            sentence = " ".join(piece.split())
            if len(re.findall(r"[A-Za-z]{2,}", re.sub(r"\\[a-zA-Z]+", "", sentence))) >= 2:
                yield whole.count("\n", 0, start + where + len(piece) - len(piece.lstrip())) + 1, sentence


def macros(path):
    return dict(re.findall(r"\\newcommand\{(\\\w+)\}\{(.*)\}", path.read_text(encoding="utf-8"))) if path else {}


def collect(args):
    values, out = macros(args.numbers), {}
    for path in args.tex:
        for line, sentence in sentences(path):
            read = re.sub(r"(\\[A-Za-z]+)(\{\})?", lambda m: values.get(m[1], m[0]), sentence)
            ident = hashlib.sha256(read.encode()).hexdigest()[:12]
            typed = re.sub(r"\\(?:ref|eqref|cref|autoref|label|texttt)\{[^}]*\}", "", CITE.sub("", sentence))
            out.setdefault(ident, {"file": path.name, "line": line, "sentence": sentence, "reads": read,
                                   "typed": [m.group().rstrip(".,") for m in COUNTED.finditer(typed)],
                                   "cites": sorted({k.strip() for m in CITE.finditer(sentence) for k in m.group(1).split(",")})})
    return out


def faults(record, found, root, labels):
    """What stands against a record, commands aside."""
    kind, basis = record.get("kind"), record.get("basis") or []
    if kind not in KINDS:
        return [f"kind is {kind!r}, not one of {', '.join(KINDS)}"]
    out = [] if record.get("verdict") == "supported" else [f"not supported: {record.get('verdict')}"]
    if KINDS[kind] and not any(b.startswith(KINDS[kind]) for b in basis):
        out.append(f"a {kind} rests on nothing of the kind {' or '.join(repr(x) for x in KINDS[kind])}")
    hard = [w for w in found["typed"] if NUMERIC.search(w)]
    if kind == "result" and hard and not any(b.startswith("$ ") for b in basis):
        out.append(f"typed by hand, without a command: {', '.join(hard)}")
    if found["cites"] and not any(b.startswith("work: ") for b in basis):
        out.append(f"cites {', '.join(found['cites'])} without a place in the work")
    for b in basis:
        if b.startswith("file: ") and not (root / b[6:].split()[0].rstrip(",;:")).exists():
            out.append(f"no such file: {b[6:].split()[0]}")
        elif b.startswith("see: ") and b[5:].split()[0].rstrip(",;.") not in labels:
            out.append(f"no such label: {b[5:].split()[0]}")
        elif b.startswith("$ ") and " => " not in b:
            out.append(f"command without its output: {b}")
        elif not b.startswith(("$ ", "file: ", "see: ", "work: ", "because: ")):
            out.append(f"cannot be read: {b}")
    return out


def run(command, root):
    try:
        done = subprocess.run(command, shell=True, cwd=root, capture_output=True, text=True, timeout=120, check=False)
    except subprocess.TimeoutExpired:
        return "(still running after two minutes)"
    return " ".join(done.stdout.split()) if done.returncode == 0 else "(failed) " + done.stderr.strip()[-200:]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("ledger", type=pathlib.Path)
    ap.add_argument("tex", type=pathlib.Path, nargs="+")
    ap.add_argument("--numbers", type=pathlib.Path)
    ap.add_argument("--root", type=pathlib.Path, default=pathlib.Path("."))
    ap.add_argument("--list", nargs="?", const="1/1", metavar="K/N")
    ap.add_argument("--merge", type=pathlib.Path)
    ap.add_argument("--prune", action="store_true")
    args = ap.parse_args()
    found = collect(args)
    ledger = json.loads(args.ledger.read_text(encoding="utf-8")) if args.ledger.exists() else {}
    labels = {x for path in args.tex for x in re.findall(r"\\label\{([^}]*)\}", path.read_text(encoding="utf-8"))}

    if args.merge:
        new = {r["id"]: r for r in json.loads(args.merge.read_text(encoding="utf-8"))}
        if strange := [i for i in new if i not in found]:
            sys.exit(f"no such sentence in the paper: {', '.join(strange)}")
        for ident, r in new.items():
            ledger[ident] = {"sentence": found[ident]["reads"], **{k: r.get(k) for k in ("kind", "basis", "verdict")}}
    if args.prune:
        ledger = {i: r for i, r in ledger.items() if i in found}
    if args.merge or args.prune:
        args.ledger.write_text(json.dumps(ledger, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"{len(ledger)} records")
        return 0

    wrong = {i: faults(ledger[i], f, args.root, labels) if i in ledger else ["not checked"] for i, f in found.items()}
    if args.list:
        part, parts = map(int, args.list.split("/"))
        todo = [{"id": i, **found[i], "missing": w} for i, w in wrong.items() if w]
        size = -(-len(todo) // parts)
        print(json.dumps(todo[(part - 1) * size:part * size], indent=1, ensure_ascii=False))
        return 0
    asked = {b[2:].rsplit(" => ", 1)[0] for i in found if i in ledger for b in ledger[i]["basis"] or [] if b.startswith("$ ") and " => " in b}
    with concurrent.futures.ThreadPoolExecutor(6) as pool:
        said = dict(zip(asked, pool.map(lambda c: run(c, args.root), asked), strict=True))
    for i in found:
        for b in (ledger.get(i) or {}).get("basis") or []:
            if b.startswith("$ ") and " => " in b:
                command, want = b[2:].rsplit(" => ", 1)
                if said[command] != " ".join(want.split()):
                    wrong[i].append(f"{command} prints {said[command][:120]!r}, not {want!r}")
    count = 0
    for i, w in wrong.items():
        if w:
            count += 1
            print(f"{i}  {found[i]['file']}:{found[i]['line']}  {'; '.join(w)}\n    {found[i]['reads'][:200]}")
    print(f"{len(found)} sentences, {len(asked)} commands run, {count} sentences open")
    return 1 if count else 0


if __name__ == "__main__":
    sys.exit(main())
