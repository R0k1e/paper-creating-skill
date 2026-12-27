#!/usr/bin/env python3
"""Does a unit still read as one line of thought? The other checks look at one sentence at a time.

    check_flow.py review.json                     read every unit that is new, changed or failed
    check_flow.py review.json --check             read nothing; exit 1 if a unit is unread or failed
    check_flow.py review.json --against OLD.txt --only abstract
                                                  compare with this text instead of the version read before

The units are the abstract and the introduction. Their chains stand in the story file, one
numbered line per link, under the headings "Chain of the abstract" and "Chain of the introduction":
    ## Chain of the abstract
    1. Users ask agents to write for others, and the documents say too much.
review.json names the file ("story": "story.md"); the rest it shares with cold_read.py.

Three things are asked of fresh readers, and a unit fails on any of them:
  chain    a second reader, given the chain, says which link each sentence serves. A sentence that
           serves none was added for some other reason; a link without a sentence is a gap; links
           out of order are a jump
  readers  five readers without the chain name sentences that bring in something nothing before
           prepared, and sentences that could go. What three of them name is a fault
  before   when the unit has changed, six readers choose between it and the version before, not
           knowing which is which. It fails if five of them prefer the old one
Results are kept in flow-log.json next to review.json, by the text of the unit and its chain.
"""

import argparse
import collections
import concurrent.futures
import hashlib
import json
import pathlib
import re
import subprocess
import sys

from cold_read import COMMAND, Paper, run

UNITS = ("abstract", "introduction")
READ = """Below is the {unit} of a research paper, its sentences numbered. Read them once, in order, as someone who has not seen the paper.
abrupt: a sentence that brings in a thing, a comparison or a reference (such as "both" or "this") that nothing before it prepared, so that you had to guess what it means or why it is said here. New information that follows from the sentence before is not abrupt.
idle: a sentence that could be deleted, after which everything else would be understood as well and nothing the paper claims would be lost.
Name only what you really stumbled on; empty lists are a good answer.
Reply with JSON only: {{"abrupt": [{{"sentence": 1, "why": "..."}}], "idle": [{{"sentence": 1, "why": "..."}}]}}

"""
MAP = """Below are the chain of the {unit} of a research paper, one link per line, and the sentences of the {unit}, numbered. For each sentence give the number of the link whose work it does. Give 0 if it does the work of none: a cost, a limit, a detail or a comparison that no link names does not belong to the nearest link. Judge what the sentence says, not where it stands.
Reply with JSON only: {{"links": [[sentence, link], ...]}}

"""
CHOOSE = """Below are two versions of the {unit} of one research paper, A and B. Which one reads as a single line of thought, each sentence following from the one before, so that you could retell it after one reading? Leave aside which one tells more.
Reply with JSON only: {{"better": "A" or "B", "why": "one sentence"}}

"""


def sentences(text):
    text = re.sub(r"(?<=[a-z])- (?=[a-z])", "", re.sub(r"\s+", " ", text))
    text = re.sub(r"\b(et al|e\.g|i\.e|cf|vs|Fig|Sec|Eq)\. ", lambda m: m[0].replace(". ", ".\u00a0"), text)
    return [s.replace("\u00a0", " ").strip() for s in re.split(r"(?<=[.?!])[\"”’']* +(?=[A-Z“\"•(])|(?<=:) *•|•", text) if s.strip()]


def chain(story, unit):
    """The links under the heading of this unit."""
    part = re.search(rf"(?ims)^#+ *chain of the {unit}\b[^\n]*\n(.*?)(?=^#|\Z)", story)
    return re.findall(r"(?m)^\s*\d+\.\s+(.+)$", part[1]) if part else []


def answer(command, prompt):
    reply = run(command, prompt, {})
    return json.loads(reply[reply.index("{") : reply.rindex("}") + 1])


def judge_chain(links, rows, maps):
    """Faults that both mappings of sentences to links show."""
    maps = [{int(s): int(k) for s, k in m["links"]} for m in maps]
    out = [f"serves no link of the chain: {rows[i - 1]}" for i in range(1, len(rows) + 1) if all(m.get(i, 0) == 0 for m in maps)]
    out += [f"no sentence for link {k}: {links[k - 1]}" for k in range(1, len(links) + 1) if all(k not in m.values() for m in maps)]
    orders = [list(dict.fromkeys(m[i] for i in sorted(m) if m[i])) for m in maps]
    if all(o != sorted(o) for o in orders):
        out.append("the links come in the order " + ", ".join(map(str, orders[0])))
    return out


def judge_readers(rows, reads):
    """(faults, notes): what more than half of the readers name, and what fewer do."""
    faults, notes = [], []
    for kind, words in (("abrupt", "comes from nowhere"), ("idle", "could go")):
        said = collections.defaultdict(list)
        for r in reads:
            for n, why in {int(x["sentence"]): x.get("why", "") for x in r.get(kind, [])}.items():
                if 1 <= n <= len(rows):
                    said[n].append(why)
        for n, whys in sorted(said.items()):
            (faults if 2 * len(whys) > len(reads) else notes).append(f"{words}, say {len(whys)} of {len(reads)}: {rows[n - 1]} ({whys[0]})")
    return faults, notes


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("config", type=pathlib.Path)
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--only", nargs="+", choices=UNITS, default=UNITS)
    ap.add_argument("--against", type=pathlib.Path)
    args = ap.parse_args()
    if args.against and len(args.only) != 1:
        sys.exit("--against needs --only with one unit")
    config, folder = json.loads(args.config.read_text()), args.config.parent
    if not config.get("story"):
        sys.exit('review.json has no "story": the file that holds the chains')
    story = (folder / config["story"]).read_text(encoding="utf-8")
    paper = Paper(folder / config["pdf"], config.get("crop", {}))
    text = {
        "abstract": lambda: paper.between("Abstract", r"(?m)^\s*(?:1\.?\s+)?Introduction\s*$"),
        "introduction": lambda: paper.section("Introduction", floats=False),
    }
    command = config.get("reader", COMMAND)
    log_path = args.config.with_name("flow-log.json")
    log = json.loads(log_path.read_text()) if log_path.exists() else {}

    def read(unit, now, links):
        rows = sentences(now)
        numbered = "\n".join(f"{i}. {s}" for i, s in enumerate(rows, 1))
        old = args.against.read_text() if args.against else log.get(unit, {}).get("text", "")
        old = "" if flat(old) == flat(now) else re.sub(r"\s+", " ", old)
        new = re.sub(r"\s+", " ", now)
        pairs = [(old, new), (new, old)] * 3 if old else []
        with concurrent.futures.ThreadPoolExecutor(7) as pool:
            reads = [pool.submit(answer, command, READ.format(unit=unit) + numbered) for _ in range(5)]
            listed = "CHAIN\n" + "\n".join(f"{i}. {k}" for i, k in enumerate(links, 1))
            maps = [pool.submit(answer, command, MAP.format(unit=unit) + listed + "\n\nSENTENCES\n" + numbered) for _ in range(2)]
            votes = [pool.submit(answer, command, CHOOSE.format(unit=unit) + f"=== A ===\n{a}\n\n=== B ===\n{b}") for a, b in pairs]
        faults, notes = judge_readers(rows, [r.result() for r in reads])
        faults = judge_chain(links, rows, [m.result() for m in maps]) + faults
        votes = [v.result() for v in votes]
        for_old = [v["why"] for v, (a, _) in zip(votes, pairs, strict=True) if (v["better"] == "A") == (a == old)]
        if votes:
            notes.append(f"{len(votes) - len(for_old)} of {len(votes)} readers prefer it to the version before")
        if len(for_old) >= 5:
            faults.append(f"{len(for_old)} of {len(votes)} readers prefer the version before ({for_old[0]})")
        return {"text": now, "links": links, "faults": faults, "notes": notes}

    now = {unit: text[unit]() for unit in args.only}
    links = {unit: chain(story, unit) for unit in args.only}

    def fresh(unit):
        return unit in log and key(log[unit]["text"], log[unit]["links"]) == key(now[unit], links[unit])

    todo = [] if args.check else [u for u in args.only if links[u] and (args.against or not fresh(u) or log[u]["faults"])]
    broken = {}
    with concurrent.futures.ThreadPoolExecutor() as pool:
        for unit, job in {u: pool.submit(read, u, now[u], links[u]) for u in todo}.items():
            try:
                log[unit] = job.result()
            except (RuntimeError, ValueError, KeyError, TypeError, subprocess.TimeoutExpired) as error:
                broken[unit] = f"a reader gave no usable answer ({error})"
    if todo:
        log_path.write_text(json.dumps(log, indent=1, ensure_ascii=False) + "\n")

    bad = 0
    for unit in args.only:
        wrong = f'the story file has no "Chain of the {unit}"' if not links[unit] else broken.get(unit)
        if not wrong and not fresh(unit):
            wrong = "changed since it was read" if unit in log else "not read"
        if wrong:
            bad += 1
            print(f"FAIL {unit}: {wrong}")
            continue
        bad += bool(log[unit]["faults"])
        print(f"{'FAIL' if log[unit]['faults'] else 'ok  '} {unit}: {len(sentences(now[unit]))} sentences, {len(links[unit])} links")
        print(*(f"     {x}" for x in log[unit]["faults"]), *(f"     note: {x}" for x in log[unit]["notes"]), sep="\n")
    print(f"{bad} problems")
    return 1 if bad else 0


def flat(text):
    return re.sub(r"\W+", " ", text).lower().strip()


def key(text, links):
    return hashlib.sha256(repr((flat(text), links)).encode()).hexdigest()


if __name__ == "__main__":
    sys.exit(main())
