#!/usr/bin/env python3
"""List sentences that tell how the work came about instead of what it is.

    check_traces.py main.pdf [--allow "words of a sentence that may stay" ...]

A paper describes the final design. That a sample was first smaller, an experiment
run again or a bug repaired does not concern the reader; what reporting rules ask for (a
departure from a plan made public, excluded runs) stays, and is named with --allow.
The script knows typical wordings, not meanings: exit 1 if one stands in the paper,
and a clean run does not prove that there is none.
"""

import argparse
import re
import sys

import pymupdf

WE = r"\bwe (?:have )?(?:\w+ )?"
TRACES = [
    r"\b(?:at first|initially|originally|in hindsight|in retrospect|by mistake|by accident)\b.*\b(?:we|test|experiment|sample|study|version|covered|used|ran)\b",
    r"\b(?:test|experiment|sample|study|analysis|set|run) (?:first|at first|initially|originally) (?:covered|used|had|included|consisted)\b",
    WE + r"(?:later|then|subsequently|afterwards) (?:extended|added|changed|fixed|corrected|repeated|replaced|dropped|removed|switched|expanded|enlarged)\b",
    WE + r"(?:extended|expanded|enlarged) (?:it|this|them|the (?:test|sample|set|experiment|study))\b",
    r"\b(?:re-?ran|re-?run|reran|run again|ran again)\b",
    r"\b(?:earlier|previous|old|first|initial|preliminary) (?:version|draft|round|run|batch|attempt|set)s? of (?:this|our|the) (?:paper|work|study|experiment|test|code|script|data|prompt)s?\b",
    r"\bfrom (?:an )?(?:earlier|older|previous) (?:runs?|sessions?|sets?|batch(?:es)?|versions?)\b",
    r"\b(?:after|when) (?:we )?(?:noticed|noticing|discovered|discovering|realized|realizing|found out)\b",
    r"\b(?:has|have|had) (?:since )?been (?:fixed|corrected|repaired|updated|rewritten)\b",
    r"\b(?:bug|typo|commit hash|quota|rate limit|time ?out|deprecated|legacy)s?\b.*\b(?:we|our)\b|\b(?:we|our)\b.*\b(?:bug fix|commit hash|quota|rate limit)s?\b",
]


def sentences(doc):
    """The sentences of the PDF, without line numbers and before the references as well as after them."""
    text = "\n".join(re.sub(r"(?m)^\s*\d{1,4}\s*$\n?", "", page.get_text()) for page in doc)
    text = re.sub(r"-\n(?=[a-z])", "", text)
    text = re.sub(r"\n(?!\n)", " ", text)
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+(?=[A-Z])", text) if s.strip()]


def traces(found, allowed=()):
    out = []
    for one in found:
        if any(re.search(p, one, re.IGNORECASE) for p in TRACES) and not any(a.lower() in one.lower() for a in allowed):
            out.append(one)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pdf")
    ap.add_argument("--allow", action="append", default=[])
    args = ap.parse_args()
    out = traces(sentences(pymupdf.open(args.pdf)), args.allow)
    for one in out:
        print(f"  tells how it came about: {one[:300]}")
    print(f"{len(out)} problems")
    return 1 if out else 0


if __name__ == "__main__":
    sys.exit(main())
