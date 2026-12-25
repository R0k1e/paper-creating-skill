#!/usr/bin/env python3
"""Show the evidence for a claim to fresh agents without the claim, and compare.

    blind_read.py research [C1 ...]     read what is new, changed or failed
    blind_read.py research --check      read nothing; exit 1 if something is left

Two readers get the question of the project, the test and the evidence files of one
claim, and say what the results show and what else could explain them. A third agent
compares: does the conclusion of each reader support the claim as it is worded? Its
verdict counts only with words quoted from the reader. Rival explanations that both
readers raise and the record does not answer are open until `ruled out` answers them.
Results are kept in research/blind-log.json by content: a changed claim or changed
evidence is read again. The evidence is sent to the model behind --reader.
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
import tempfile

import records

COMMAND = "claude -p --model claude-sonnet-5-6 --tools Read --allowedTools Read --strict-mcp-config --no-session-persistence"
STANDS = ("supported", "narrowed")
TEXT = (".csv", ".tsv", ".txt", ".md", ".json", ".tex")
READ = """You are given the results of an experiment. Nobody tells you what the experimenters believe.

QUESTION: {question}
WHAT WAS DONE: {test}

Say, in this order:
SHOWS: the strongest conclusion these results support, in one or two sentences, with its limits: for which systems or cases, how large, how certain.
NOT SHOWN: what one might be tempted to conclude from them and should not.
RIVALS: at most two other explanations that these results leave open, the most serious first. Write NONE if there is none.
"""
JUDGE = """Two readers saw the evidence for a claim, but not the claim. Compare. Do not judge the evidence yourself.

CLAIM: {claim}
ANSWERED IN THE RECORD: {ruled}

For each reader give a verdict: "supports" if their conclusion says at least as much as the claim, "weaker" if the claim says more (more general, larger, causal where they are not), "against" if they contradict it, "other" if they speak of something else. Quote the words that show it, copied exactly from that reader, 4 to 40 words, and for "weaker" or "against" say in one sentence what the claim says too much.
Then list the rival explanations that readers raise under RIVALS, but only those that would make the CLAIM as worded false or unproven if they were true, and that the record does not answer, each once, with the numbers of the readers who raise it.
JSON only: {{"readers": [{{"verdict": "...", "quote": "...", "excess": "..."}}], "rivals": [{{"what": "...", "readers": [1]}}]}}
"""


def flat(text):
    return re.sub(r"\W+", " ", text).lower().strip()


def run(command, prompt, images=()):
    with tempfile.TemporaryDirectory(prefix="blind") as folder:
        for image in images:
            pathlib.Path(folder, image.name).write_bytes(image.read_bytes())
        if images:
            prompt += "\n\nFirst open these files: " + ", ".join(str(pathlib.Path(folder, i.name)) for i in images)
        done = subprocess.run(shlex.split(command), input=prompt, capture_output=True, text=True, cwd=folder, timeout=600, check=False)
    if done.returncode or not done.stdout.strip():
        raise RuntimeError((done.stderr or done.stdout or "no answer").strip()[-200:])
    return done.stdout.strip()


def judge(command, claim, ruled, answers):
    prompt = JUDGE.format(claim=claim, ruled=ruled or "nothing")
    prompt += "".join(f"\n=== READER {i} ===\n{a}\n" for i, a in enumerate(answers, 1))
    for _ in range(2):
        reply = run(command, prompt)
        found = json.loads(reply[reply.index("{") : reply.rindex("}") + 1])
        quoted = [flat(r["quote"]) and all(flat(p) in flat(a) for p in re.split(r"\.{3}|…", r["quote"])) for r, a in zip(found["readers"], answers, strict=True)]
        if all(quoted):
            return found
    raise ValueError("the verdict is not backed by the readers' words")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("folder", type=pathlib.Path)
    ap.add_argument("claims", nargs="*")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--reader", default=COMMAND)
    ap.add_argument("--judge", default=COMMAND)
    args = ap.parse_args()
    folder = args.folder.resolve()
    entries, _ = records.load(folder)
    question = next((e.text for e in entries.values() if e.id[0] == "Q"), "")
    log_path = folder / "blind-log.json"
    log = json.loads(log_path.read_text()) if log_path.exists() else {}
    chosen = [e for e in entries.values() if e.id[0] == "C" and e.get("status") in STANDS and (not args.claims or e.id in args.claims)]
    if not chosen:
        sys.exit("no claim that is supported or narrowed")

    def material(claim):
        paths = [folder.parent / p for v in claim.all("evidence") for p in re.split(r",\s*", v)]
        if not paths or not claim.get("test") or not all(p.is_file() for p in paths):
            raise ValueError("needs `test` and `evidence` files that exist")
        text = "".join(f"\n--- {p.name} ---\n{p.read_text(encoding='utf-8')}" for p in paths if p.suffix in TEXT)
        return text, [p for p in paths if p.suffix not in TEXT]

    def key(claim):
        text, images = material(claim)
        parts = (question, claim.text, claim.get("test"), text, [i.read_bytes() for i in images], claim.all("ruled out"))
        return hashlib.sha256(repr(parts).encode()).hexdigest()[:16]

    def read(claim):
        text, images = material(claim)
        prompt = READ.format(question=question, test=claim.get("test")) + text
        seen = hashlib.sha256(repr((prompt, [i.read_bytes() for i in images])).encode()).hexdigest()[:16]
        old = log.get(claim.id, {})
        if old.get("seen") == seen:
            answers = old["answers"]  # only the claim or its answers to rivals changed
        else:
            with concurrent.futures.ThreadPoolExecutor(2) as pool:
                answers = list(pool.map(lambda _: run(args.reader, prompt, images), range(2)))
        found = judge(args.judge, claim.text, "; ".join(claim.all("ruled out")), answers)
        return {"key": key(claim), "seen": seen, "claim": claim.text, "answers": answers, **found}

    def problems(claim):
        entry = log.get(claim.id)
        if not entry:
            return ["not read"]
        if entry["key"] != key(claim):
            return ["the claim or its evidence changed since it was read"]
        out = [f"reader {n}: {r['verdict']}. {r.get('excess', '')}".strip() for n, r in enumerate(entry["readers"], 1) if r["verdict"] != "supports"]
        return out + [f"not ruled out: {r['what']}" for r in entry["rivals"] if len(set(r["readers"])) > 1]

    faults = {}
    for claim in chosen:
        try:
            faults[claim.id] = problems(claim)
        except ValueError as error:
            faults[claim.id] = [str(error)]
    if not args.check:
        todo = [c for c in chosen if faults[c.id]]
        with concurrent.futures.ThreadPoolExecutor(5) as pool:
            jobs = {pool.submit(read, c): c for c in todo}
            for job in concurrent.futures.as_completed(jobs):
                claim = jobs[job]
                try:
                    log[claim.id] = job.result()
                    faults[claim.id] = problems(claim)
                except (RuntimeError, ValueError, KeyError, TypeError, subprocess.TimeoutExpired) as error:
                    faults[claim.id] = [f"no usable answer ({error})"]
        log_path.write_text(json.dumps(log, indent=1, ensure_ascii=False) + "\n")
    for claim in chosen:
        print(f"{'FAIL' if faults[claim.id] else 'ok  '} {claim.id}: {claim.text}", *(f"     {x}" for x in faults[claim.id]), sep="\n")
        for r in log.get(claim.id, {}).get("rivals", []):
            if len(set(r["readers"])) == 1:
                print(f"     note, one reader: {r['what']}")
    return 1 if any(faults.values()) else 0


if __name__ == "__main__":
    sys.exit(main())
