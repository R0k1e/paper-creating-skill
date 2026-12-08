#!/usr/bin/env python3
"""Track which sentences about cited works have been checked against the works.

A sentence that cites a work is checked once, by reading the work. This script
keeps a ledger of the checked sentences, keyed by the sentence's own text, so
that only a new or changed sentence is checked again.

    check_claims.py LEDGER.json FILE.tex [FILE.tex ...]
        list the citing sentences that are not in the ledger as supported;
        exit 1 if there is any
    check_claims.py LEDGER.json FILE.tex ... --record ID --verdict supported \
            --evidence "quote or location in the work"
        record the result for one listed sentence (verdicts: supported,
        unchecked); ID is the id printed by the listing
    check_claims.py LEDGER.json FILE.tex ... --prune
        drop ledger entries whose sentence is no longer in the sources

The script does not judge a claim: a reader does, and records the result.
"""

import argparse
import datetime
import hashlib
import json
import pathlib
import re
import sys

CITE = re.compile(r"\\cite[a-zA-Z]*\*?(?:\[[^\]]*\])*\{([^}]*)\}")
END = re.compile(r"(?<=[.!?])\s+(?=[A-Z\\])")
VERDICTS = ("supported", "unchecked")


def sentences(path: pathlib.Path):
    """Yield (line, sentence, keys) for every sentence of `path` that cites."""
    text, starts, pos = [], [], 0
    for number, line in enumerate(path.read_text().splitlines(), 1):
        line = re.sub(r"(?<!\\)%.*", "", line)
        if not line.strip():
            line = "\n\n"  # a blank line ends a sentence
        starts.append((pos, number))
        text.append(line + " ")
        pos += len(line) + 1
    joined = "".join(text)
    offset = 0
    for block in re.split(r"\n\n+|\\item\b|\\paragraph\{[^}]*\}|\\(?:sub)*section\*?\{[^}]*\}", joined):
        begin = joined.find(block, offset)
        offset = begin + len(block)
        cursor = begin
        for piece in END.split(block):
            where = joined.find(piece, cursor)
            cursor = where + len(piece)
            keys = sorted({k.strip() for m in CITE.finditer(piece) for k in m.group(1).split(",")})
            if not keys:
                continue
            sentence = " ".join(piece.split())
            line = max(n for p, n in starts if p <= where)
            yield line, sentence, keys


def ident(sentence: str) -> str:
    return hashlib.sha256(sentence.encode()).hexdigest()[:12]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("ledger", type=pathlib.Path)
    parser.add_argument("tex", type=pathlib.Path, nargs="+")
    parser.add_argument("--record", metavar="ID")
    parser.add_argument("--verdict", choices=VERDICTS)
    parser.add_argument("--evidence", default="")
    parser.add_argument("--prune", action="store_true")
    args = parser.parse_args()

    ledger = json.loads(args.ledger.read_text()) if args.ledger.exists() else {}
    found = {}
    for path in args.tex:
        for line, sentence, keys in sentences(path):
            found[ident(sentence)] = {"file": path.name, "line": line, "sentence": sentence, "keys": keys}

    if args.record:
        if args.record not in found:
            sys.exit(f"check_claims: no citing sentence with id {args.record} in the given files")
        if not args.verdict:
            sys.exit("check_claims: --record needs --verdict")
        entry = dict(found[args.record])
        entry.pop("line")
        entry.update(verdict=args.verdict, evidence=args.evidence, checked=datetime.date.today().isoformat())
        ledger[args.record] = entry
        args.ledger.write_text(json.dumps(ledger, indent=1, ensure_ascii=False, sort_keys=True) + "\n")
        print(f"recorded {args.record}: {args.verdict}")
        return 0

    if args.prune:
        gone = [key for key in ledger if key not in found]
        for key in gone:
            del ledger[key]
        args.ledger.write_text(json.dumps(ledger, indent=1, ensure_ascii=False, sort_keys=True) + "\n")
        print(f"pruned {len(gone)} entries")
        return 0

    pending = 0
    for key, entry in sorted(found.items(), key=lambda item: (item[1]["file"], item[1]["line"])):
        verdict = ledger.get(key, {}).get("verdict")
        if verdict == "supported":
            continue
        pending += 1
        state = "not checked" if verdict is None else verdict
        print(f"{key}  {entry['file']}:{entry['line']}  [{state}]  {', '.join(entry['keys'])}")
        print(f"    {entry['sentence']}")
    print(f"{len(found)} citing sentences, {pending} to check")
    return 1 if pending else 0


if __name__ == "__main__":
    sys.exit(main())
