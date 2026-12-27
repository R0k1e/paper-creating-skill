#!/usr/bin/env python3
"""Give pieces of a compiled paper to fresh readers and check what they took from them.

    cold_read.py review.json              read every piece that is new, changed or failed
    cold_read.py review.json --check      read nothing; exit 1 if a piece is unread or failed
    cold_read.py review.json --cut DIR    only write the pieces to DIR, to look at them
    cold_read.py review.json --only glance title

The script cuts the pieces out of the PDF, starts each reader in an empty folder with
one piece and a fixed question, and has a second model compare the answers with the
points written down beforehand. A point counts only with words quoted from the answer,
and the script checks that the quotation is there; a decoy point that no answer can
contain guards against a grader that agrees with everything. Results are kept in review-log.json
next to the configuration, by the content of the piece: an edit makes its result stale.

review.json, beside the paper:
    {"pdf": "main.pdf",
     "field": "natural language processing",
     "problem": "the problem in a user's words, for the search test",
     "glance": ["Figure 1", "Figure 2", "Table 1"],
     "main_table": "Table 1",
     "expect": {"title": ["what the reader must say", ...], "glance": [...], ...}}
Pieces: title, search, glance, table, abstract, introduction, front (first three pages
as text), summary and skim (the PDF itself, as a user hands it to an agent), "Figure N" (without its caption), "section: HEADING".
A point that starts with "detail: " supports another one: a reader who misses it is told of, and does not fail the piece.
Mark it so when the point is written down, not after it was missed.
{{Name}} in a point is filled from the paper's own numbers: "numbers": "numbers.tex", a file of \\newcommand{\\Name}{...}.
Optional: "readers" (2), "reader" and "grader" (commands that take the prompt on stdin
and can read files in the current folder), "kept"
({"glance": [{"what": "as printed", "why": "answered in Section 2"}]}: unclear things left so), "crop" ({"Figure 1": [page, x0, y0, x1, y1]}).
"""

import argparse
import collections
import concurrent.futures
import hashlib
import json
import pathlib
import re
import shlex
import subprocess
import sys
import tempfile

import pymupdf

COMMAND = "claude -p --model claude-sonnet-5-6 --tools Read --allowedTools Read --strict-mcp-config --no-session-persistence"
CAPTION = re.compile(r"\s*(Figure|Fig\.|Table)\s+(\d+)\s*[:.|]")
RETELL = "What is new in it, what should a user do with it, and how far can it be trusted? "
UNCLEAR = "End with a list headed UNCLEAR: at most three things that most kept you from understanding it, the worst first. Leave out what you could work out, and details you merely missed. Write NONE if there is nothing."
POINTS_ONLY = ("title", "search", "figure", "summary", "skim")  # too short, without its caption, or asked as a user would
PDF = ("summary", "skim")  # the reader gets the PDF itself and turns its pages as it likes
ASK = {
    "title": "This is the title of a research paper in {field}. What is it about, what do you think was done or found, and what else could it mean? ",
    "search": "Someone has this problem: {problem} List the twelve queries you would search with to find research on it, most likely first, one per line and nothing else.",
    "glance": "You glance at a research paper before deciding whether to read it: its title, its first figures and its main table. What is it about, why does it matter, what did they do, and what came out, with numbers? Would you read on? ",
    "figure": "Say in one sentence the point of this image from a research paper. If it makes more than one, list them. What did you notice first? ",
    "table": "You skim research papers title first, then the main table. What is compared, and which row is the baseline? What does each measure mean, which direction is good, what is perfect? What came out, with numbers? ",
    "abstract": "Retell this paper in three sentences, with its main number and what that is a share of. ",
    "introduction": "From this introduction alone: what kind of thing is it about, why care, what shows that it really happens, what is unknown and why can existing work not settle it, what was done, what was found? " + RETELL,
    "front": "These are the first pages of a paper, as extracted text, so drawings are lost. A busy colleague asks whether it is worth their time. Tell them what it is about, why it matters, what was done and found, with numbers. " + RETELL,
    "summary": "I searched for papers on this and found this one. Summarise it for me.",
    "skim": "I found this paper. Is it worth my time? Have a quick look and tell me.",
    "section": "This is one section of a research paper. What does it claim or define, on what evidence, and what would you as a reviewer not yet believe? ",
}


def clean(text):
    """Text without the line numbers of a submission template, on single spaces."""
    lines = [x for x in text.splitlines() if not re.fullmatch(r"\s*\d{1,4}\s*", x)]
    return re.sub(r"[ \t]+", " ", re.sub(r"(\w)-\n(?=[a-z])", r"\1", "\n".join(lines))).strip()


class Paper:
    def __init__(self, path, crop):
        self.file = pathlib.Path(path).read_bytes()
        self.doc = pymupdf.open(path)
        sizes = collections.Counter()
        for page in self.doc:
            for span in self.spans(page):
                sizes[round(span["size"], 1)] += len(span["text"])
        self.body = sizes.most_common(1)[0][0]
        self.headings = [self.find_headings(page) for page in self.doc]
        self.floats = {}
        for number, page in enumerate(self.doc):
            self.find_floats(number, page)
        for name, (page, *box) in crop.items():
            if name in self.floats:
                self.floats[name] = (page - 1, pymupdf.Rect(box), self.floats[name][2])

    @staticmethod
    def spans(page):
        for block in page.get_text("dict")["blocks"]:
            for line in block.get("lines", []):
                yield from line["spans"]

    def find_headings(self, page):
        """(number, title) of the section headings whose number is set apart from the title."""
        lines = [(x["bbox"], "".join(s["text"] for s in x["spans"]).strip(), x["spans"][0]["size"])
                 for b in page.get_text("dict")["blocks"] for x in b.get("lines", [])]
        large = [x for x in lines if x[2] > self.body + 0.5]
        return [(n[1], t[1]) for n in large if re.fullmatch(r"\d{1,2}|[A-Z]", n[1])
                for t in large if abs(t[0][1] - n[0][1]) < 3 and 0 <= t[0][0] - n[0][2] < 30]

    def find_floats(self, number, page):
        blocks = [(pymupdf.Rect(b[:4]), b[4]) for b in page.get_text("blocks") if b[6] == 0]
        captions = [(r, CAPTION.match(t)) for r, t in blocks if CAPTION.match(t)]
        prose = [
            pymupdf.Rect(span["bbox"])
            for span in self.spans(page)
            if abs(span["size"] - self.body) < 0.15 and len(span["text"].split()) > 3
        ]
        drawn = [r for r in page.cluster_drawings() if r.width > 20] + [
            pymupdf.Rect(i["bbox"]) for i in page.get_image_info()
        ]
        for rect, match in captions:
            name = f"{'Table' if match[1] == 'Table' else 'Figure'} {match[2]}"
            if name in self.floats:
                continue
            walls = [r for r in prose + [c for c, _ in captions if c != rect] if r.x0 < rect.x1 and r.x1 > rect.x0]
            top = max([r.y1 for r in walls if r.y1 <= rect.y0 + 1], default=page.rect.y0 + 36)
            low = min([r.y0 for r in walls if r.y0 >= rect.y1 - 1], default=page.rect.y1 - 50)
            if rect.y0 - top >= 25:  # the caption stands below its float
                box = pymupdf.Rect(rect.x0, top, rect.x1, rect.y0)
            else:
                box = pymupdf.Rect(rect.x0, rect.y1, rect.x1, low)
            inside = [r for r in drawn if r.intersects(box) and r.width < page.rect.width * 0.95]
            if inside:  # keep the drawing and the labels next to it, not a title above it
                tight = pymupdf.Rect(inside[0])
                for r in inside:
                    tight |= r
                texts = [r for r, _ in blocks if r != rect and r.intersects(box)]
                for _ in range(4):
                    for r in texts:
                        if r.intersects(tight + (-14, -14, 14, 14)):
                            tight |= r
                box = pymupdf.Rect(tight.x0, max(tight.y0, box.y0), tight.x1, min(tight.y1, box.y1))
            self.floats[name] = (number, box, rect)

    def picture(self, name, caption=True):
        number, box, text = self.floats[name]
        area = (box | text) if caption else box
        return self.doc[number].get_pixmap(dpi=170, clip=area + (-3, -3, 3, 3 if caption else -1)).tobytes("png")

    def title(self):
        big = max(s["size"] for s in self.spans(self.doc[0]) if len(s["text"].strip()) > 3)
        return " ".join(s["text"].strip() for s in self.spans(self.doc[0]) if s["size"] > big - 0.5)

    def text(self, pages=None, floats=True):
        """The running text; floats follow the page they stand on, captions included, or are left out."""
        out = []
        for number in range(min(pages or len(self.doc), len(self.doc))):
            areas = [box | cap for page, box, cap in self.floats.values() if page == number]
            prose, inside = [], []
            for block in self.doc[number].get_text("blocks"):
                if block[6]:
                    continue
                middle = pymupdf.Point((block[0] + block[2]) / 2, (block[1] + block[3]) / 2)
                words = block[4]
                for n, title in self.headings[number]:  # a number on a line of its own would pass for a line number
                    words = re.sub(rf"(?m)^{n}\s*\n(?={re.escape(title)})", f"{n} ", words)
                (inside if any(middle in a for a in areas) else prose).append(words)
            out += prose + (inside if floats else [])
        return clean("\n".join(out))

    def between(self, start, stop, floats=True):
        """The text from the heading `start` to the next line that matches `stop`."""
        text = self.text(floats=floats)
        begin = re.search(rf"(?m)^\s*(?:\d+(?:\.\d+)*\.?\s+)?{re.escape(start)}\s*$", text)
        if not begin:
            sys.exit(f"heading not found in the PDF: {start}")
        end = re.search(stop, text[begin.end() :])
        return text[begin.end() : begin.end() + end.start() if end else None].strip()

    def section(self, heading, floats=True):
        number = re.search(rf"(?m)^\s*(\d+(?:\.\d+)*)\.?\s+{re.escape(heading)}\s*$", self.text())
        if not number:
            return self.between(heading, r"(?m)^\s*(?:\d+|[A-Z])\.?\s+[A-Z][^\n]{2,70}$", floats)
        parts = number[1].split(".")
        after = [".".join([*parts[:i], str(int(parts[i]) + 1)]) for i in reversed(range(len(parts)))]
        titles = {n: t for page in self.headings for n, t in page}
        stops = [rf"{re.escape(n)}\.?\s+{re.escape(titles[n]) if n in titles else '[A-Z]'}" for n in after]
        stops += [rf"{re.escape(t)}\s*$" for t in ("Limitations", "Acknowledgments", "Acknowledgements", "References")]
        return self.between(heading, rf"(?m)^\s*(?:{'|'.join(stops)})", floats)


def pieces(paper, config):
    """name -> (question, text, {file: png})"""
    ask = {k: v.format(field=config.get("field", "its field"), problem=config.get("problem", "")) for k, v in ASK.items()}
    main = config.get("main_table", "Table 1")
    out = {}
    for name in config["expect"]:
        kind = "figure" if name.startswith("Figure") else name.split(":")[0]
        if kind not in ask:
            sys.exit(f"unknown piece: {name}")
        text, files = "", {}
        if kind in ("title", "glance", "table"):
            text = f"Title: {paper.title()}"
        if kind == "glance":
            files = {f.replace(" ", "_") + ".png": paper.picture(f) for f in config.get("glance", ["Figure 1", "Figure 2", main])}
        elif kind == "table":
            files = {"table.png": paper.picture(main)}
        elif kind == "figure":
            files = {"image.png": paper.picture(name, caption=False)}
        elif kind == "abstract":
            text = paper.title() + "\n\n" + paper.between("Abstract", r"(?m)^\s*(?:1\.?\s+)?Introduction\s*$")
        elif kind == "introduction":
            text = paper.section("Introduction")
        elif kind == "front":
            text = paper.text(3)
        elif kind in PDF:
            files = {"paper.pdf": paper.file}
        elif kind == "section":
            text = paper.section(name.split(":", 1)[1].strip())
        out[name] = (ask[kind], text, files)
    return out


def run(command, prompt, files):
    with tempfile.TemporaryDirectory(prefix="read") as folder:
        for name, data in files.items():
            pathlib.Path(folder, name).write_bytes(data)
        pdf = [n for n in files if n.endswith(".pdf")]
        if pdf:
            prompt += f"\n\n{pathlib.Path(folder, pdf[0])}"
            if command.startswith("claude "):  # also report which pages it opens
                command += " --output-format stream-json --verbose"
        elif files:
            prompt += "\n\nFirst open these image files: " + ", ".join(str(pathlib.Path(folder, n)) for n in files)
        done = subprocess.run(shlex.split(command), input=prompt, capture_output=True, text=True, cwd=folder, timeout=600, check=False)
    if done.returncode or not done.stdout.strip():
        raise RuntimeError((done.stderr or done.stdout or "no answer").strip()[-300:])
    return unpack(done.stdout) if "stream-json" in command else done.stdout.strip()


def unpack(stream):
    """The answer in a stream of events, after a line with the pages that were opened."""
    pages, answer = [], ""
    for line in stream.splitlines():
        event = json.loads(line)
        if event.get("type") == "result":
            answer = event.get("result", "")
        for part in event.get("message", {}).get("content", []) if event.get("type") == "assistant" else []:
            if part.get("type") == "tool_use" and "file_path" in part.get("input", {}):
                pages.append(str(part["input"].get("pages", "all")))
    if not answer.strip():
        raise RuntimeError("the reader gave no answer")
    return f"[pages opened: {', '.join(pages) or 'none'}]\n{answer.strip()}"


GRADE = """Readers were given one piece of a paper and asked about it. Below are the points a reader should take from it, and their answers. Judge only what the answers say; do not help them.
For each point and each reader, quote the words of the answer that state it, copied exactly, 4 to 40 words. If the answer does not state it, states it wrongly or only guesses it, give "".
Then list under "unclear" what the answers give under their heading UNCLEAR, and nothing else: each thing once, with the numbers of the readers who say so.
Reply with JSON only: {"points": [{"point": 1, "quotes": ["reader 1", "reader 2"]}], "unclear": [{"what": "...", "readers": [1]}]}

"""


DETAIL = "detail: "


def fill(expect, source):
    """The points with {{Name}} replaced by the value of \\Name, so that no number is typed twice."""
    value = {n: re.sub(r"[$\\{}]", "", v) for n, v in re.findall(r"\\newcommand\{\\(\w+)\}\{(.*)\}", source)}

    def one(match):
        if match[1] not in value:
            sys.exit(f"review.json asks for a number the paper does not have: {match[1]}")
        return value[match[1]]
    return {name: [re.sub(r"\{\{(\w+)\}\}", one, p) for p in points] for name, points in expect.items()}


def flat(text):
    return re.sub(r"\W+", " ", text).lower().strip()


DECOY = "the paper proves a bound on the number of colours a planar graph needs"


def stated(quote, answer):
    """Is every part of the quotation, which may leave words out with dots, in the answer?"""
    parts = [flat(p) for p in re.split(r"\.{3}|\u2026", quote)]
    return any(parts) and all(p in flat(answer) for p in parts)


def grade(command, points, answers, kept):
    """Which points are missing from which answers. A miss is graded twice, and a decoy guards against a yes to all."""
    asked = [*points, DECOY]
    got, unclear = {}, []
    for attempt in range(2):
        left = [p for p in asked if p == DECOY or not all(got.get(p, [False]))]
        if left == [DECOY]:
            break
        prompt = GRADE + "POINTS\n" + "\n".join(f"{i}. {p.removeprefix(DETAIL)}" for i, p in enumerate(left, 1))
        if kept:
            prompt += "\n\nSETTLED, not to be listed under unclear again:\n" + "\n".join(f"- {k['what']}" for k in kept)
        prompt += "".join(f"\n\n=== ANSWER OF READER {i} ===\n{a}" for i, a in enumerate(answers, 1))
        reply = run(command, prompt, {})
        result = json.loads(reply[reply.index("{") : reply.rindex("}") + 1])
        quotes = {int(p["point"]): p["quotes"] for p in result["points"]}
        for i, point in enumerate(left, 1):
            given = (quotes.get(i, []) + [""] * len(answers))[: len(answers)]
            now = [stated(q, a) for q, a in zip(given, answers, strict=True)]
            got[point] = [x or y for x, y in zip(now, got.get(point, now), strict=True)]
        if any(got[DECOY]):
            raise ValueError("the grader accepted a point that no answer contains")
        if not attempt:
            unclear = result.get("unclear", [])
    missed = [{"point": p, "readers": [n for n, ok in enumerate(got[p], 1) if not ok]} for p in points if not all(got[p])]
    return missed, unclear


def search(paper, answers):
    """Words that most searchers use and neither the title nor the abstract has."""
    have = flat(paper.title() + " " + paper.between("Abstract", r"(?m)^\s*(?:1\.?\s+)?Introduction\s*$")).split()
    stems, queries = {w[:5] for w in have}, [flat(q) for a in answers for q in a.splitlines() if q.strip()]
    count = collections.Counter(w for q in queries for w in set(q.split()) if len(w) > 3)
    return [f"{w} ({n} of {len(queries)} queries)" for w, n in count.most_common(25) if n * 6 >= len(queries) and w[:5] not in stems]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("config", type=pathlib.Path)
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--cut", type=pathlib.Path)
    ap.add_argument("--only", nargs="+")
    args = ap.parse_args()
    config = json.loads(args.config.read_text())
    if not config.get("expect"):
        sys.exit("review.json has no points to expect: write them from the story file first")
    config["expect"] = fill(config["expect"], (args.config.parent / config["numbers"]).read_text() if config.get("numbers") else "")
    paper = Paper(args.config.parent / config["pdf"], config.get("crop", {}))
    parts = pieces(paper, config)
    if args.cut:
        for name, (question, text, files) in parts.items():
            folder = args.cut / re.sub(r"\W+", "_", name)
            folder.mkdir(parents=True, exist_ok=True)
            (folder / "piece.txt").write_text(question + "\n\n" + text)
            for file, data in files.items():
                (folder / file).write_bytes(data)
        print(f"{len(parts)} pieces in {args.cut}")
        return 0

    log_path = args.config.with_name("review-log.json")
    log = json.loads(log_path.read_text()) if log_path.exists() else {}
    count, reader = config.get("readers", 2), config.get("reader", COMMAND)
    keys = {
        name: hashlib.sha256(repr((question, text, paper.text() if "paper.pdf" in files else sorted(files.items()))).encode()).hexdigest()[:16]
        for name, (question, text, files) in parts.items()
    }

    def asks(name):
        return ("figure" if name.startswith("Figure") else name) not in POINTS_ONLY

    def kept(name):
        items = config.get("kept", {}).get(name, [])
        if any(not k.get("why", "").strip() for k in items):
            sys.exit(f"{name}: something is kept without a reason")
        return items

    def state(name):
        old = log.get(name)
        if not old:
            return "not read"
        if old["key"] != keys[name]:
            return "changed since it was read"
        if old["expect"] != config["expect"][name]:
            return "points changed since it was read"
        still = [w for w in old["unclear"] if w not in [k["what"] for k in kept(name)]]
        return "failed" if still or any(not m["point"].startswith(DETAIL) for m in old["missed"]) else "ok"

    def read(name):
        question, text, files = parts[name]
        prompt = question + (UNCLEAR if asks(name) else "") + (f"\n\n{text}" if text else "")
        before = log.get(name, {})
        if before.get("key") == keys[name] and before["expect"] != config["expect"][name]:
            answers = before["answers"]  # only the points changed: judge the same answers again
        else:
            with concurrent.futures.ThreadPoolExecutor(count) as pool:
                answers = list(pool.map(lambda _: run(reader, prompt, files), range(count)))
        entry = {"key": keys[name], "expect": config["expect"][name], "answers": answers, "missed": [], "unclear": [], "notes": []}
        if name == "search":
            entry["notes"] = search(paper, answers)
        else:
            entry["missed"], unclear = grade(config.get("grader", COMMAND), config["expect"][name], answers, kept(name))
            for item in unclear:  # what several readers stumble on is a fault, what one does is a note
                entry["unclear" if len(set(item["readers"])) >= min(2, count) and asks(name) else "notes"].append(item["what"])
        old = log.get(name, {})
        dropped = [p for p in old.get("expect", []) if p not in entry["expect"]]
        entry["dropped"] = old.get("dropped", []) + dropped
        entry["rounds"] = old.get("rounds", 0) + 1 if old.get("missed") or old.get("unclear") else 1
        return entry

    chosen = [n for n in parts if not args.only or n in args.only]
    todo = [] if args.check else [n for n in chosen if state(n) != "ok"]
    broken = []
    with concurrent.futures.ThreadPoolExecutor(6) as pool:
        jobs = {pool.submit(read, n): n for n in todo}
        for job in concurrent.futures.as_completed(jobs):
            try:
                log[jobs[job]] = job.result()
            except (RuntimeError, ValueError, KeyError, TypeError, subprocess.TimeoutExpired) as error:
                broken.append(f"{jobs[job]}: the reader or grader gave no usable answer ({error})")
    if todo:
        log_path.write_text(json.dumps(log, indent=1, ensure_ascii=False) + "\n")

    bad = len(broken)
    print(*broken, sep="\n", end="\n" if broken else "")
    for name in chosen:
        now, entry = state(name), log.get(name, {})
        bad += now != "ok"
        print(f"{'ok  ' if now == 'ok' else 'FAIL'} {name}" + ("" if now in ("ok", "failed") else f": {now}"))
        if now not in ("ok", "failed"):
            continue
        for n, answer in enumerate(entry["answers"], 1):
            if answer.startswith("[pages opened"):
                print(f"     reader {n} {answer.splitlines()[0].strip('[]')}")
        for miss in entry["missed"]:
            print(f"     not taken in by reader {', '.join(map(str, miss['readers']))} of {count}: {miss['point']}")
        for item in kept(name):
            print(f"     kept: {item['what']} ({item['why']})")
        for what in [w for w in entry["unclear"] if w not in [k["what"] for k in kept(name)]]:
            print(f"     unclear to several readers: {what}")
        for what in entry["notes"]:
            print(f"     note: {what}")
        for point in entry["dropped"]:
            print(f"     no longer expected: {point}")
        if now == "failed" and entry["rounds"] > 2:
            print(f"     failed {entry['rounds'] - 1} times before: rewrite the piece from its chain, or go one step up")
    for name in sorted(n for n, (page, *_) in paper.floats.items() if n.startswith("Figure") and page < config.get("main_pages", 0)):
        if name not in parts:
            bad += 1
            print(f"FAIL {name}: no point is written down for it")
    print(f"{bad} problems")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
