#!/usr/bin/env python3
"""Run every check of a paper and say whether it is finished.

    check_all.py review.json

Exit 0 only if every script passes, every piece has been read cold in its present form
and understood, the abstract and the introduction hold together, and no finding is open.
It reads nothing itself: run cold_read.py, check_flow.py and check_needed.py first.

review.json holds, besides what cold_read.py uses:
    "main_pages": the pages the venue allows for the main text
    "venue": {"name": "...", "rules": "address of its call and format rules", "checked": "2026-01-31"}
        looked up for this venue and year, never remembered. Its folder of official style files
        goes to check_template.py
    "checks": [["check_layout.py", "{pdf}", "--page-limit", "{pages}", "--end-marker", "HEADING AFTER THE MAIN TEXT"],
               ["check_tightness.py", "main.tex", "--pages", "{pages}"],
               ["check_template.py", "main.tex", "--official", "FOLDER"],
               ["check_figures.py", "{pdf}"],
               ["check_traces.py", "{pdf}"],
               ["check_citations.py", "refs.bib", "--tex", "main.tex"],
               ["check_claims.py", "claims.json", "main.tex", "--numbers", "numbers.tex", "--root", ".."],
               ["check_needed.py", "review.json", "main.tex", "--numbers", "numbers.tex", "--check"]]
        paths are relative to review.json. All eight belong here: one that is missing fails the
        paper, unless "skipped" says why it does not apply
    "skipped": {"check_tightness.py": "written in Word"}     optional
    "brief": "../research/brief.md"     optional: the page the author agreed to. The script
        checks that the author decided it and that no `never say` phrase is in the PDF
findings.json, beside it, holds what a reviewer or the writer found:
    [{"where": "Section 4.1", "fault": "the words at fault, copied from the paper",
      "problem": "what is wrong", "status": "open"}]
    "fixed"   the script checks that the words at fault are gone from the PDF
    "kept"    needs "why"; "decided by the author" needs the author's own decision
    "open"    everything else
"""

import argparse
import concurrent.futures
import json
import pathlib
import re
import subprocess
import sys

import pymupdf

NEEDED = {"check_layout.py": "nobody looks at the ends of lines, columns and pages",
          "check_tightness.py": "nobody looks for columns stretched to look full",
          "check_template.py": "nobody compares the template with the venue's",
          "check_figures.py": "nobody looks at resolution and fonts",
          "check_traces.py": "nobody looks for how the work came about",
          "check_citations.py": "nobody looks up the references",
          "check_claims.py": "nobody knows what the sentences rest on",
          "check_needed.py": "nobody asks whether a sentence should be there at all"}
HERE = pathlib.Path(__file__).resolve().parent


def flat(text):
    return re.sub(r"\W+", "", re.sub(r"(?m)^\s*\d{1,4}\s*$", "", text)).lower()


def findings(path, pdf):
    if not path.exists():
        return ["findings.json is missing: no review has been recorded"]
    text, out = flat("\n".join(page.get_text() for page in pymupdf.open(pdf))), []
    for item in json.loads(path.read_text()):
        status, name = item.get("status", "open"), f"{item.get('where', '?')}: {item.get('problem', '?')}"
        if status == "fixed":
            fault = flat(item.get("fault", ""))
            if not fault:
                out.append(f"marked fixed without the words at fault: {name}")
            elif fault in text:
                out.append(f"marked fixed, but the words are still there: {name}")
        elif status == "kept":
            if not item.get("why", "").strip():
                out.append(f"kept without a reason: {name}")
        else:
            out.append(f"open: {name}")
    return out


def brief(path, pdf):
    """What stands against the page agreed with the author."""
    if not path.exists():
        return [f"{path.name} is missing"]
    text, page = path.read_text(encoding="utf-8"), flat("\n".join(p.get_text() for p in pymupdf.open(pdf)))
    out = [] if re.search(r"(?m)^- decided: *author", text) else ["the author has not decided the sentence of the paper"]
    return out + [f"must not be in the paper: {x}" for x in re.findall(r"(?m)^- never say: *(.+)$", text) if flat(x) in page]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("config", type=pathlib.Path)
    path = ap.parse_args().config.resolve()
    config, folder = json.loads(path.read_text()), path.parent
    if not config.get("checks"):
        sys.exit('review.json names no "checks"')

    def call(command):
        words = [str(HERE / command[0]), *(w.replace("{pdf}", config["pdf"]).replace("{pages}", str(config.get("main_pages"))) for w in command[1:])]
        return subprocess.run([sys.executable, *words], capture_output=True, text=True, cwd=folder, check=False)

    commands = [*config["checks"], ["cold_read.py", path.name, "--check"], ["check_flow.py", path.name, "--check"]]
    failed = 0
    with concurrent.futures.ThreadPoolExecutor() as pool:
        for command, done in zip(commands, pool.map(call, commands), strict=True):
            failed += done.returncode != 0
            print(f"{'FAIL' if done.returncode else 'ok  '} {command[0]}")
            if done.returncode:
                lines = (done.stdout + done.stderr).strip().splitlines()
                print(*(f"     {x}" for x in lines[-12:]), sep="\n")
    left = findings(path.with_name("findings.json"), folder / config["pdf"])
    venue = config.get("venue") or {}
    left += [f'review.json: "venue" has no "{x}": look up the rules of this venue and year' for x in ("name", "rules", "checked") if not venue.get(x)]
    left += [] if config.get("main_pages") else ['review.json has no "main_pages"']
    named, skipped = {c[0] for c in config["checks"]}, config.get("skipped") or {}
    left += [f'"checks" has no {name}: {why}' for name, why in NEEDED.items() if name not in named and not str(skipped.get(name, "")).strip()]
    if config.get("brief"):
        left += brief(folder / config["brief"], folder / config["pdf"])
    failed += bool(left)
    print(f"{'FAIL' if left else 'ok  '} findings, brief and venue", *(f"     {x}" for x in left), sep="\n")
    print("not finished" if failed else "finished")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
