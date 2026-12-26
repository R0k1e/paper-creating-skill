#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["pymupdf", "playwright"]
# ///
"""Do all public pieces of a paper say the same thing, no more than the paper, and clearly?

    check_launch.py launch.json            compare, and show new or changed pieces to fresh readers
    check_launch.py launch.json --check    compare only; exit 1 if a piece is unread or failed
    check_launch.py launch.json --links    also open every link, as someone who is not signed in

launch.json:
    {"paper": "main.pdf",
     "decided": "author, 2026-03-01",
     "name": "Lost in the Middle",
     "sentence": "the one sentence that every piece carries, in these words or shorter",
     "numbers elsewhere": {"4,000": "stars of the repository, not a result"},
     "never say": ["solves"],
     "pieces": {"readme": {"file": "../release/README.md", "expect": ["what a reader must say"]},
                "page": {"file": "page/index.html", "expect": [...]},
                "video": {"file": "clip.mp4", "expect": [...]}}}

A reader gets what a passer-by sees: the first screen of a page (on a computer and on a
phone), the first 45 lines of a README and its first picture, eight moments of a video without sound,
a picture, a whole .txt, the slides of a .pdf, or a poster (a .pdf of one page) as small as it looks from afar. Every number in a piece has to be in the paper. Reading is done
by cold_read.py of paper-writing, which has to be installed beside this skill; "reader" and
"grader" set the commands, as there.
"""

import argparse
import concurrent.futures
import hashlib
import json
import pathlib
import re
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request

import pymupdf
from make_pages import sheet, single

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "paper-writing" / "scripts"))
try:
    from cold_read import COMMAND, grade, run
except ImportError:
    sys.exit("needs the skill paper-writing beside this one (scripts/cold_read.py)")

ASK = {
    ".md": "You came across this repository. Below is the top of its page. What is it, who is it for, and what would you do next? ",
    ".html": "You opened a link; the pictures show the first screen on a computer and on a phone. What is this about, what did they find, and what could you do with it? Is anything cut off, overlapping or hard to read? ",
    ".mp4": "The picture shows eight moments of a short silent video, left to right and top to bottom. Tell what happens and what its point is. ",
    ".png": "You see this picture in a feed. What is it about, and would you stop for it? ",
    ".pdf": "You work in this field. These are the slides of a conference talk, in order, without what is said. What was the question, how was it tested, what are the main results, and what is their limit? What would you ask the speaker? ",
    "poster": "You work in this field and walk past this poster at a conference, at some distance. What is it about, and what did they find? Would you go nearer? ",
    ".txt": "You see this text online. What is it about, and what did they find? ",
}
NUMBER = re.compile(r"(?<![\w.#/-])\d[\d,]*(?:\.\d+)?\s?%?(?![\w/-])")
LINK = re.compile(r"https?://[^\s)\"'<>\]]+")


def words(path):
    """What a piece says, without code, addresses and markup."""
    if path.suffix == ".pdf":
        return "\n".join(page.get_text() for page in pymupdf.open(path))
    if path.suffix not in (".md", ".html", ".txt"):
        return ""
    text = path.read_text(encoding="utf-8")
    text = re.sub(r"(?s)<(script|style|pre|code)\b.*?</\1>|```.*?```|`[^`]*`|<!--.*?-->", " ", text)
    return re.sub(r"\]\([^)]*\)", "]", LINK.sub(" ", re.sub(r"<[^>]+>", " ", text)))


def number(text):
    return text.replace(" ", "").replace(",", "").rstrip("%")


def faults(name, path, config, known):
    if not path.exists():
        return ["the file is missing"]
    out, text = [], words(path)
    if text:
        if config["name"].lower() not in " ".join(text.split()).lower():
            out.append(f"does not name it: {config['name']}")
        elsewhere = {number(n) for n in config.get("numbers elsewhere", {})}
        for found in dict.fromkeys(m[0].strip() for m in NUMBER.finditer(text)):
            plain = number(found)
            small = "%" not in found and plain.isdigit() and int(plain) <= 12
            if not small and plain not in known and plain not in elsewhere:
                out.append(f"a number that is not in the paper: {found}")
        out += [f"must not be said: {x}" for x in config.get("never say", []) if re.search(rf"(?i)\b{re.escape(x)}\b", text)]
        out += [f"unfinished: {m[0]}" for m in re.finditer(r"(?i)\b(?:todo|tbd|lorem|coming soon)\b|X{4}\.X{5}", text if path.suffix == ".pdf" else path.read_text(encoding="utf-8"))]
    return out


def screens(path):
    from playwright.sync_api import Error, sync_playwright

    with sync_playwright() as p:
        try:
            browser = p.chromium.launch(channel="chrome")
        except Error:
            browser = p.chromium.launch()
        out = {}
        for name, width, height in (("computer.png", 1280, 800), ("phone.png", 390, 844)):
            page = browser.new_page(viewport={"width": width, "height": height})
            page.goto(path.resolve().as_uri())
            page.wait_for_timeout(500)
            out[name] = page.screenshot()
        browser.close()
    return out


def sheets(path):
    """Slides on sheets of twelve; a poster 600 pixels wide, so that only what is large can be read."""
    doc = pymupdf.open(path)
    if len(doc) == 1:
        return {"poster.png": single(doc[0], 600)}
    return {f"slides{first // 12 + 1}.png": sheet(doc, range(first, min(first + 12, len(doc))), 3) for first in range(0, len(doc), 12)}


def seen(path):
    """(text, {file: bytes}) as a passer-by meets it."""
    if path.suffix == ".html":
        return "", screens(path)
    if path.suffix == ".pdf":
        return "", sheets(path)
    if path.suffix == ".mp4":
        length = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
                                      capture_output=True, text=True, check=True).stdout)
        with tempfile.TemporaryDirectory() as tmp:
            sheet = pathlib.Path(tmp, "video.png")
            subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(path), "-vf", f"fps={8 / length},scale=720:-1,tile=2x4:padding=8", "-frames:v", "1", str(sheet)], check=True)
            return "", {"video.png": sheet.read_bytes()}
    if path.suffix == ".png":
        return "", {"picture.png": path.read_bytes()}
    text = path.read_text(encoding="utf-8")
    if path.suffix == ".md":
        text = "\n".join(text.splitlines()[:45])
        for link in re.findall(r"!\[[^\]]*\]\(([^)\s]+)|src=[\"']([^\"']+)", text):
            picture = path.parent / (link[0] or link[1])
            if picture.suffix == ".png" and picture.exists():
                return text, {"picture.png": picture.read_bytes()}
    return text, {}


def dead(link):
    """None if the link opens, else why not."""
    request = urllib.request.Request(link, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(request, timeout=20):
            return None
    except urllib.error.HTTPError as error:
        return None if error.code in (403, 429) else f"answers {error.code}"  # refuses programs, not people
    except (urllib.error.URLError, TimeoutError, OSError) as error:
        return str(getattr(error, "reason", error))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("config", type=pathlib.Path)
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--links", action="store_true")
    args = ap.parse_args()
    config, folder = json.loads(args.config.read_text(encoding="utf-8")), args.config.resolve().parent
    text = "\n".join(page.get_text() for page in pymupdf.open(folder / config["paper"]))
    known = {number(m) for m in re.findall(r"\d[\d,]*(?:\.\d+)?", text)}
    log_path = args.config.with_name("launch-log.json")
    log = json.loads(log_path.read_text()) if log_path.exists() else {}
    pieces = {n: (folder / p["file"], p.get("expect", [])) for n, p in config["pieces"].items()}
    keys = {n: hashlib.sha256(p.read_bytes()).hexdigest()[:16] for n, (p, _) in pieces.items() if p.exists()}

    def state(name):
        old = log.get(name)
        if not pieces[name][1]:
            return "nothing is written down that a reader should take from it"
        if not old or old["key"] != keys.get(name) or old["expect"] != pieces[name][1]:
            return "not read in its present form"
        return "failed" if old["missed"] or old["unclear"] else "ok"

    def read(name):
        path, expect = pieces[name]
        shown, pictures = seen(path)
        ask = ASK["poster" if "poster.png" in pictures else path.suffix] + "End with a list headed UNCLEAR: at most three things that most kept you from understanding it, or NONE."
        count = config.get("readers", 2)
        with concurrent.futures.ThreadPoolExecutor(count) as pool:
            answers = list(pool.map(lambda _: run(config.get("reader", COMMAND), ask + (f"\n\n{shown}" if shown else ""), pictures), range(count)))
        missed, unclear = grade(config.get("grader", COMMAND), expect, answers, [])
        both = [u["what"] for u in unclear if len(set(u["readers"])) >= min(2, count)]
        return {"key": keys[name], "expect": expect, "answers": answers, "missed": missed, "unclear": both,
                "notes": [u["what"] for u in unclear if u["what"] not in both]}

    bad = 0
    if not str(config.get("decided", "")).lower().startswith("author"):
        bad += 1
        print("FAIL the author has not decided the name and the sentence")
    todo = [] if args.check else [n for n in pieces if n in keys and state(n).startswith("not read")]
    with concurrent.futures.ThreadPoolExecutor(6) as pool:
        for name, job in [(n, pool.submit(read, n)) for n in todo]:
            try:
                log[name] = job.result()
            except (RuntimeError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as error:
                print(f"{name}: the reader gave no usable answer ({error})")
    if todo:
        log_path.write_text(json.dumps(log, indent=1, ensure_ascii=False) + "\n")
    for name, (path, _) in pieces.items():
        now, wrong = state(name), faults(name, path, config, known)
        bad += now != "ok" or bool(wrong)
        print(f"{'ok  ' if now == 'ok' and not wrong else 'FAIL'} {name}" + ("" if now in ("ok", "failed") else f": {now}"))
        print(*(f"     {x}\n" for x in wrong), sep="", end="")
        if now in ("ok", "failed"):
            print(*(f"     not taken in by {len(m['readers'])} readers: {m['point']}\n" for m in log[name]["missed"]), sep="", end="")
            print(*(f"     unclear: {x}\n" for x in log[name]["unclear"]), *(f"     note: {x}\n" for x in log[name]["notes"]), sep="", end="")
    if args.links:
        links = sorted({m.rstrip(".,;") for p, _ in pieces.values() if p.suffix in (".md", ".html", ".txt") and p.exists() for m in LINK.findall(p.read_text(encoding="utf-8"))})
        with concurrent.futures.ThreadPoolExecutor(8) as pool:
            for link, why in zip(links, pool.map(dead, links), strict=True):
                if why:
                    bad += 1
                    print(f"FAIL {link}: {why}")
        print(f"{len(links)} links opened")
    print("not ready" if bad else "ready")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
