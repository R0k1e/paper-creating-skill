#!/usr/bin/env python3
"""Say what is missing from, or wrong in, the record of a research project.

    check_research.py --new research       write the empty files
    check_research.py research             what is missing; exit 1 if anything is
    check_research.py research --numbers   also run the command behind each number
    check_research.py research --seal R1   take the fingerprint of a run's raw data
    check_research.py research --handoff   may writing start? implies --numbers

Commands and data paths are taken from the folder that holds research/. --numbers runs
the commands written in claims.md: use it only on a record you trust. Gaps are listed
under NOW when they cannot be made good later, and under BEFORE WRITING otherwise.
"""

import argparse
import concurrent.futures
import hashlib
import json
import pathlib
import re
import shlex
import subprocess
import sys

import records

CLAIM = ("open", "supported", "narrowed", "refuted", "dropped")
RUN = ("planned", "running", "done", "failed", "void")
STANDS = ("supported", "narrowed")
NUMBER = re.compile(r"-?\d+(?:\.\d+)?")


def files(path):
    return sorted(p for p in path.rglob("*") if p.is_file()) if path.is_dir() else [path]


def fingerprint(root, places):
    total = hashlib.sha256()
    for place in places:
        for file in files(root / place):
            total.update(str(file.relative_to(root)).encode())
            with file.open("rb") as data:
                total.update(hashlib.file_digest(data, "sha256").digest())
    return total.hexdigest()


def places(entry, field):
    return [p for value in entry.all(field) for p in re.split(r",\s*", value) if p and p.lower() != "unknown"]


def value_of(line, root):
    """None if the command behind a number still prints it, otherwise what is wrong."""
    stated, sep, command = line.partition("=")
    want = NUMBER.search(stated.replace(",", ""))
    if not sep or not want or not command.strip():
        return f"write a number as `value = command`: {line}"
    try:
        done = subprocess.run(shlex.split(command), capture_output=True, text=True, cwd=root, timeout=600, check=False)
    except (OSError, ValueError, subprocess.TimeoutExpired) as error:
        return f"{stated.strip()}: the command does not run ({error})"
    found = NUMBER.findall(done.stdout.replace(",", ""))
    if done.returncode or not found:
        return f"{stated.strip()}: the command prints no number ({(done.stderr or done.stdout).strip()[-120:]})"
    digits = len(want[0].partition(".")[2])
    if round(float(found[-1]), digits) != float(want[0]):
        return f"{stated.strip()}: the command now gives {found[-1]}"
    return None


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("folder", type=pathlib.Path)
    ap.add_argument("--new", action="store_true")
    ap.add_argument("--numbers", action="store_true")
    ap.add_argument("--handoff", action="store_true")
    ap.add_argument("--seal", nargs="+", metavar="RUN", default=[])
    args = ap.parse_args()
    folder = args.folder.resolve()
    root, seals_path = folder.parent, folder / "seals.json"
    if args.new:
        folder.mkdir(parents=True, exist_ok=True)
        for name in records.FILES:
            path = folder / f"{name}.md"
            if not path.exists():
                path.write_text(f"# {name.capitalize()}\n", encoding="utf-8")
        print(f"files in {folder}")
        return 0

    entries, faults = records.load(folder)
    kinds = {letter: [e for e in entries.values() if e.id[0] == letter] for letter in "QCRWSDB"}
    seals = json.loads(seals_path.read_text()) if seals_path.exists() else {}
    for ident in args.seal:
        run = entries.get(ident)
        where = places(run, "data") if run else []
        if not where or not all((root / p).exists() for p in where):
            sys.exit(f"{ident}: no such run, or its data are not there")
        seals[ident] = fingerprint(root, where)
        print(f"sealed {ident}")
    if args.seal:
        seals_path.write_text(json.dumps(seals, indent=1) + "\n")

    now, later = [f"record: {f}" for f in faults], []

    def need(entry, names, into, why=""):
        for name in names:
            if not entry.get(name):
                into.append(f"{entry.id}: no `{name}`{why}")

    for entry in entries.values():
        for name in ("runs", "for", "findings", "closest"):
            now.extend(f"{entry.id}: `{name}` names {i}, which is not there" for i in entry.ids(name) if i not in entries)
    if not kinds["Q"]:
        now.append("claims.md: no question (Q1)")
    for q in kinds["Q"]:
        need(q, ("who cares", "real case", "expected", "stop if"), now)
        if not q.get("decided").startswith("author"):
            now.append(f"{q.id}: the author has not decided that it is worth asking")
    for c in kinds["C"]:
        status = c.get("status")
        if status not in CLAIM:
            now.append(f"{c.id}: `status` is one of {', '.join(CLAIM)}")
        used = [entries[i] for i in c.ids("runs") if i in entries]
        if status == "open":
            need(c, ("doubt", "test", "holds if", "fails if"), now, ", to be written before the run")
        elif status in STANDS:
            need(c, ("doubt", "test", "holds if", "fails if", "evidence", "number", "ruled out", "insight"), later)
            if not any(r.get("status") == "done" for r in used):
                later.append(f"{c.id}: is {status} without a finished run")
            later += [f"{c.id}: rests on {r.id}, which is {r.get('status') or 'without status'}" for r in used if r.get("status") != "done"]
        if status in ("narrowed", "refuted", "dropped"):
            need(c, ("why",), now)
        later += [f"{c.id}: evidence not found: {p}" for p in places(c, "evidence") if not (root / p).exists()]
    for r in kinds["R"]:
        status = r.get("status")
        if status not in RUN:
            now.append(f"{r.id}: `status` is one of {', '.join(RUN)}")
        need(r, ("for",), now)
        if status in ("running", "done", "failed", "void"):
            need(r, ("date", "setting", "command", "data"), now)
        if status in ("failed", "void"):
            need(r, ("why",), now)
        if status == "done":
            need(r, ("result",), later)
            gone = [p for p in places(r, "data") if not (root / p).exists()]
            now += [f"{r.id}: data not found: {p}" for p in gone]
            if places(r, "data") and not gone:
                if r.id not in seals:
                    now.append(f"{r.id}: raw data have no fingerprint (--seal {r.id})")
                elif seals[r.id] != fingerprint(root, places(r, "data")):
                    now.append(f"{r.id}: raw data have changed since they were sealed")
    roles = [w.get("role") for w in kinds["W"]]
    if "closest" not in roles:
        later.append("related.md: no closest work")
    if "baseline" not in roles and not any(w.get("used") for w in kinds["W"]):
        later.append("related.md: no baseline, used or rejected with a reason")
    if not kinds["S"]:
        later.append("related.md: no search recorded (S1), so nothing says where one looked")
    for w in kinds["W"]:
        need(w, ("link", "role"), later)
        if w.get("role") == "closest":
            need(w, ("does", "does not", "quote"), later)
        if w.get("role") == "baseline":
            need(w, ("used",), later)
    for d in kinds["D"]:
        need(d, ("by", "date", "why"), later)
    for s in kinds["S"]:
        need(s, ("terms", "where", "date"), later)

    wrong = []
    if args.numbers or args.handoff:
        lines = [(c.id, n) for c in kinds["C"] if c.get("status") in STANDS for n in c.all("number")]
        with concurrent.futures.ThreadPoolExecutor(6) as pool:
            results = pool.map(lambda x: value_of(x[1], root), lines)
        wrong = [f"{i}: {fault}" for (i, _), fault in zip(lines, results, strict=True) if fault]
        print(f"{len(lines) - len(wrong)} of {len(lines)} numbers come out as stated")

    hand = []
    if args.handoff:
        if len(kinds["B"]) != 1:
            hand.append("brief.md holds one chosen sentence (B1), the others as `candidate`")
        for b in kinds["B"]:
            need(b, ("candidate", "findings", "closest", "difference", "weakness", "leave out"), hand)
            if not b.get("decided").startswith("author"):
                hand.append(f"{b.id}: the author has not chosen the sentence")
            for i in b.ids("findings"):
                if i in entries and entries[i].get("status") not in STANDS:
                    hand.append(f"{b.id}: finding {i} is {entries[i].get('status') or 'without status'}")
            missing = [c.id for c in kinds["C"] if c.get("main") == "yes" and c.id not in b.ids("findings")]
            hand += [f"{b.id}: main claim {i} is not among the findings" for i in missing]
        log = folder / "blind-log.json"
        read = json.loads(log.read_text()) if log.exists() else {}
        for c in kinds["C"]:
            if c.get("main") == "yes" and c.get("status") in STANDS and c.id not in read:
                hand.append(f"{c.id}: its evidence has not been read blind (blind_read.py)")

    for title, items in (("NOW, cannot be made good later", now), ("BEFORE WRITING", later), ("NUMBERS", wrong), ("HANDING OVER", hand)):
        if items:
            print(f"\n{title}", *(f"  {x}" for x in items), sep="\n")
    count = len(now) + len(later) + len(wrong) + len(hand)
    print(f"\n{count} gaps" if count else "nothing missing")
    return 1 if count else 0


if __name__ == "__main__":
    sys.exit(main())
