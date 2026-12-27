#!/usr/bin/env python3
"""Should each sentence be in the paper at all? The other checks ask whether it is right.

    check_needed.py review.json FILE.tex ... [--numbers numbers.tex]          read what is new or changed
    check_needed.py review.json FILE.tex ... [--numbers numbers.tex] --check  read nothing; exit 1 if
                                                                              a sentence is unread or named

Five fresh readers get the abstract and one section at a time, appendix included, and name
  idle    a fact no reader has a use for: that nothing went wrong, how a tool was handled, a detail told twice
  doubt   a sentence that hands them an objection for nothing: what was not done, a flaw too small to matter
Sentences that open, sum up or link are not their business: check_flow.py and the review look at those.
What more than half of them name is a fault. It is cut or, if it carries a fact the reader needs,
reworded to state that fact. The writer always finds a reason for a sentence, so the readers decide.

A sentence is judged once, in its present words and numbers: asking again until the answer is
pleasant is not possible. Its new version is judged when it changes. A sentence that has to stay
stands in review.json with the reason, which is printed each time:
    "needed": [{"words": "the first words of the sentence", "why": "the venue asks for it"}]
Answers are kept in needed-log.json next to review.json.
"""

import argparse
import bisect
import concurrent.futures
import json
import pathlib
import re
import subprocess
import sys

from check_claims import HEADING, closing, collect
from check_flow import answer
from cold_read import COMMAND

READERS = 5
KINDS = {"idle": "could go", "doubt": "raises a doubt for nothing"}
ASK = """You review a research paper. Below are its abstract and one of its sections, as LaTeX source, the sentences of the section numbered. Tables, figures and equations are left out, and a line marked (heading) is there only for orientation. Name the sentences that should not be there.
idle: a fact no reader has a use for: it reports that nothing went wrong, how a tool or file was handled, how a check was repaired, or what the authors will do later; or it tells the same detail a second time in this section.
doubt: a sentence, or half of one, that hands the reader an objection for nothing. It volunteers that something was not done or not checked, or a flaw too small to matter; or it names a possible bias of the authors' own procedure before giving the check that answers it, where the check and its result would do. Judge the wording: what was done can be said plainly without it.
Not to be named:
- a sentence that opens, sums up or links: the point of a paragraph, a pointer to a section or table, the conclusion taking up the findings again;
- a caption saying what the text says, since it is read alone;
- a detail of what was done that someone repeating the work needs, however small, and a result;
- a limit, a cost or an exception that changes what a reader concludes, and where data can be found.
Name only sentences you would really strike or reword in a review. Empty lists are a good answer.
Reply with JSON only: {"idle": [{"sentence": 1, "why": "..."}], "doubt": [{"sentence": 1, "why": "..."}]}

"""


def headings(text):
    """The texts of all headings, as check_claims gives them."""
    return {" ".join(text[m.end() + 1:closing(text, m.end()) - 1].split()) for m in HEADING.finditer(text)}


def units(paths, found):
    """Yield (name, [(id, sentence, is heading)]) for the text before the first section and for each section."""
    for path in paths:
        text = path.read_text(encoding="utf-8")
        titles = headings(text)
        marks = [(text.count("\n", 0, m.start()) + 1, " ".join(text[m.end() + 1:closing(text, m.end()) - 1].split()))
                 for m in re.finditer(r"(?m)^[ \t]*\\(?:sub)?section\*?(?=\{)", text)]
        parts = [[] for _ in range(len(marks) + 1)]
        for ident, f in sorted(found.items(), key=lambda x: x[1]["line"]):
            if f["file"] == path.name:
                parts[bisect.bisect_right([line for line, _ in marks], f["line"])].append((ident, f["reads"], f["sentence"] in titles))
        for name, part in zip(["Abstract", *(n for _, n in marks)], parts, strict=True):
            if any(not head for *_, head in part):
                yield name, part


def count(part, replies):
    """What the readers said of each sentence: {id: {"idle": [why], "doubt": [why], "of": readers}}."""
    out = {i: {"idle": [], "doubt": [], "of": len(replies)} for i, _, head in part if not head}
    for reply in replies:
        for kind in KINDS:
            for n, why in {int(x["sentence"]): str(x.get("why", "")) for x in reply.get(kind, [])}.items():
                if 1 <= n <= len(part) and part[n - 1][0] in out:
                    out[part[n - 1][0]][kind].append(why)
    return out


def named(entry):
    """The faults of one sentence. A reader who names it under both heads counts once for each."""
    return [f"{words}, say {len(entry[kind])} of {entry['of']} ({entry[kind][0]})" for kind, words in KINDS.items() if 2 * len(entry[kind]) > entry["of"]]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("config", type=pathlib.Path)
    ap.add_argument("tex", type=pathlib.Path, nargs="+")
    ap.add_argument("--numbers", type=pathlib.Path)
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    config, log_path = json.loads(args.config.read_text(encoding="utf-8")), args.config.with_name("needed-log.json")
    log = json.loads(log_path.read_text(encoding="utf-8")) if log_path.exists() else {}
    keep = config.get("needed", [])
    if any(not k.get("words", "").strip() or not k.get("why", "").strip() for k in keep):
        sys.exit('"needed" holds an entry without its words or its reason')
    found = collect(args)
    parts = list(units(args.tex, found))
    abstract = " ".join(s for _, s, head in parts[0][1] if not head) if parts and parts[0][0] == "Abstract" else ""
    command, broken = config.get("reader", COMMAND), []

    def unread(part):
        return [i for i, _, head in part if not head and i not in log]

    if not args.check:
        with concurrent.futures.ThreadPoolExecutor(12) as pool:
            jobs = {}
            for name, part in parts:
                if unread(part):
                    rows = "\n".join(f"{n}. {'(heading) ' if head else ''}{s}" for n, (_, s, head) in enumerate(part, 1))
                    prompt = f"{ASK}ABSTRACT\n{abstract}\n\nSECTION: {name}\n{rows}"
                    jobs[name, tuple(unread(part))] = part, [pool.submit(answer, command, prompt) for _ in range(READERS)]
            for (name, new), (part, replies) in jobs.items():
                try:
                    said = count(part, [r.result() for r in replies])
                except (RuntimeError, ValueError, KeyError, TypeError, AttributeError, subprocess.TimeoutExpired) as error:
                    broken.append(f"{name}: a reader gave no usable answer ({error})")
                    continue
                log.update({i: {"sentence": found[i]["reads"], **said[i]} for i in new})
        log = {i: e for i, e in log.items() if i in found}
        log_path.write_text(json.dumps(log, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")

    bad = 0
    for name, part in parts:
        for ident, sentence, head in part:
            if head:
                continue
            wrong = named(log[ident]) if ident in log else ["not read"]
            why = next((k["why"] for k in keep if sentence.startswith(k["words"])), "")
            if wrong:
                bad += not why
                print(f"{'kept' if why else 'FAIL'} {found[ident]['file']}:{found[ident]['line']}  {name}: {sentence[:200]}")
                print(*(f"     {w}" for w in wrong), *([f"     kept: {why}"] if why else []), sep="\n")
    print(*broken, f"{sum(not h for _, p in parts for *_, h in p)} sentences, {bad} problems", sep="\n")
    return 1 if bad or broken else 0


if __name__ == "__main__":
    sys.exit(main())
