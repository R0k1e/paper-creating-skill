#!/usr/bin/env python3
"""Is a repository ready to be made public?

    check_release.py REPO [--private words.txt] [--try "COMMAND" ...] [--copy DIR] [--tex DIR]

Looks at the files git would publish, and at every earlier version of them:
  - keys, tokens, private keys and passwords. The place is printed, never the value;
  - e-mail addresses, and paths into somebody's home folder;
  - words of --private, one per line: names, projects, hosts. Keep that file outside REPO;
  - files that should not be there: .env, caches, editor and system files, over 50 MB;
  - what has to be there: README, LICENSE, CITATION.cff, and the files the README links to.
--try clones the last commit into an empty folder and runs the commands there, one after
    another, without your variables and with an empty home folder. It runs the project's
    own code, so use it on your own project.
--copy puts what would be published, without its history, into the new folder DIR: for the
    two agents of references/opensource.md, who read it for leaks and use it as a stranger.
--tex looks through the sources of a paper: arXiv publishes them, comments included.

Exit status is 1 if anything stands against publishing. No service is contacted, except by
the commands of --try.
"""

import argparse
import concurrent.futures
import itertools
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

SECRETS = {
    "private key": r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
    "API key": r"\b(?:sk|pk|rk)-[A-Za-z0-9_-]{20,}|\bAIza[A-Za-z0-9_-]{30,}|\bAKIA[A-Z0-9]{16}\b",
    "access token": r"\bgh[pousr]_[A-Za-z0-9]{30,}|\bgithub_pat_\w{30,}|\bhf_[A-Za-z0-9]{30,}|\bxox[abprs]-[\w-]{10,}|\bglpat-[\w-]{20,}",
    "password or key in an assignment": r"(?i)\b\w*(?:api_?key|secret|passwd|password|access_?token)\w*[\"']?\s*[:=]\s*[\"'][^\"'\s{}$<>]{12,}[\"']",
    "password in an address": r"\b[a-z][a-z0-9+]*://[^/\s:@]+:[^/\s:@{}$<>]{4,}@",
}
TRACES = {
    "e-mail address": r"\b[\w.+-]+@(?!example\.|users\.noreply\.)(?![\w.-]+\.(?i:example|test|invalid)\b)[\w-]+\.[A-Za-z]{2,}\b",
    "path into a home folder": r"(?:/Users|/home)/(?!runner\b|user\b|USER\b)[A-Za-z][\w.-]+/|[A-Z]:\\Users\\\w+",
}
JUNK = re.compile(r"(^|/)(\.env(\.(?!example|sample)\w+)?|\.DS_Store|Thumbs\.db|__pycache__|\.ipynb_checkpoints|node_modules|\.venv|\.idea)(/|$)|\.(pyc|swp|orig|bak)$")
BIG = 50 * 2**20


def git(repo, *args):
    return subprocess.run(["git", "-C", str(repo), *args], capture_output=True, check=True).stdout


def scan(text, rules):
    """(what, line number) for every match; the match itself is never returned."""
    low = text.lower()
    for what, rule in rules.items():
        if isinstance(rule, tuple):  # a private word: the plain search is many times faster, and mostly finds nothing
            word, rule = rule
            if word not in low:
                continue
        for match in re.finditer(rule, text):
            yield what, text.count("\n", 0, match.start()) + 1


def read_words(path):
    if not path:
        return {}
    words = [w.strip() for w in path.read_text(encoding="utf-8").splitlines() if w.strip() and not w.startswith("#")]
    return {f"private word no. {n}": (w.lower(), rf"(?i)(?<!\w){re.escape(w)}(?!\w)") for n, w in enumerate(words, 1)}


def scan_file(job):
    repo, name, rules = job
    path = repo / name
    out = [f"{name}: {what} in the name" for what, _ in scan(name, rules)]
    if JUNK.search(name):
        out.append(f"{name}: should not be published")
    if not path.is_file():
        return out
    if path.stat().st_size > BIG:
        return [*out, f"{name}: {path.stat().st_size // 2**20} MB, not looked into; put it where data are kept, and link it"]
    data = path.read_bytes()
    if b"\0" in data[:8000]:
        return out
    places = {}
    for what, line in scan(data.decode(errors="replace"), rules):
        places.setdefault(what, []).append(line)
    return out + [f"{name}:{lines[0]}: {what}" + (f" ({len(lines)} times)" if len(lines) > 1 else "") for what, lines in places.items()]


def files(repo, rules, pool):
    names = [n for n in git(repo, "ls-files", "-z").decode().split("\0") if n]
    return names, [x for out in pool.map(scan_file, [(repo, n, rules) for n in names], chunksize=16) for x in out]


def scan_log(job):
    """Matches in one piece of the log, as (file, what, commit), and the commit and file it ends in."""
    lines, commit, name, rules = job
    hit = any(True for _ in scan("".join(lines), rules))
    found, authors, message = {}, set(), False
    for line in lines:
        if line.startswith("commit "):
            commit, _, author = line[7:].rstrip("\n").partition(" ")
            name, message = "commit message", True
            authors.add(author)
        elif line.startswith("diff --git "):
            message = False
        elif line.startswith(("--- a/", "+++ b/")):
            name = line[6:].rstrip("\n")
        elif hit and (message or line[:1] in "+-"):
            for what, _ in scan(line if message else line[1:], rules):
                found.setdefault((name, what), commit)
    return found, authors


def pieces(repo, rules):
    """The log in pieces that each begin with a commit or a file, so that they can be read side by side."""
    log = subprocess.Popen(["git", "-C", str(repo), "log", "--all", "-p", "--no-color", "--format=commit %h %an <%ae>%n%B"],
                           stdout=subprocess.PIPE, text=True, encoding="utf-8", errors="replace")
    lines, size, commit, start = [], 0, "", ""
    for line in log.stdout:
        new = line.startswith("commit ")
        if size > 4 * 2**20 and (new or line.startswith("diff --git ")):
            yield lines, start, "", rules
            lines, size, start = [], 0, commit
        if new:
            commit = line[7:].split(" ")[0]
        lines.append(line)
        size += len(line)
    if log.wait():
        raise SystemExit("git log failed: the history was not looked through")
    yield lines, start, "", rules


def history(repo, rules, pool):
    """What only earlier versions hold. Deleting a file does not take it out of the history."""
    found, authors, todo = {}, set(), pieces(repo, rules)
    while batch := list(itertools.islice(todo, 16)):  # a few at a time, so that a long history fits in memory
        for some, names in pool.map(scan_log, batch):
            authors |= names
            for key, commit in some.items():
                found.setdefault(key, commit)
    return found, authors


def presence(repo, names):
    out, top = [], {n.lower() for n in names if "/" not in n}
    for need, why in (("readme", "nobody knows what it is"), ("license", "nobody may use it"), ("citation.cff", "GitHub offers no way to cite it")):
        if not any(n.startswith(need) for n in top):
            out.append(f"no {need.upper()}: {why}")
    readme = next((n for n in names if n.lower() in ("readme.md", "readme.rst", "readme")), None)
    if readme:
        text = (repo / readme).read_text(encoding="utf-8", errors="replace")
        links = re.findall(r"\]\(([^)\s]+)", text) + re.findall(r"(?:src|href)=[\"']([^\"']+)", text)
        for link in links:
            target = link.split("#")[0]
            if target and not re.match(r"[a-z]+:|/", target) and not any(n == target.strip("./") or n.startswith(target.strip("./") + "/") for n in names):
                out.append(f"{readme}: links to {target}, which is not published")
        for word in re.findall(r"\b(?:TODO|FIXME|TBD|XXXX\.XXXXX|coming soon)\b", text, re.IGNORECASE):
            out.append(f"{readme}: unfinished ({word})")
    return out


def attempt(repo, commands):
    out = []
    with tempfile.TemporaryDirectory(prefix="release", ignore_cleanup_errors=True) as tmp:
        clone, home = pathlib.Path(tmp, "clone"), pathlib.Path(tmp, "home")
        home.mkdir()
        subprocess.run(["git", "clone", "-q", "--depth", "1", repo.resolve().as_uri(), str(clone)], check=True)
        env = {"PATH": os.environ["PATH"], "HOME": str(home), "LANG": "C.UTF-8", "TMPDIR": tmp}
        for command in commands:
            try:
                done = subprocess.run(command, shell=True, cwd=clone, env=env, capture_output=True, text=True, timeout=900, check=False)
            except subprocess.TimeoutExpired:
                out.append(f"in a fresh copy, still running after 15 minutes: {command}")
                break
            if done.returncode:
                out.append(f"in a fresh copy, failed: {command}\n       " + "\n       ".join((done.stderr or done.stdout).strip().splitlines()[-4:]))
                break
            print(f"ok   in a fresh copy: {command}")
    return out


def export(repo, folder):
    """The published files alone, as somebody would find them."""
    if folder.exists():
        raise SystemExit(f"{folder} exists; name a new folder")
    subprocess.run(["git", "clone", "-q", "--depth", "1", repo.as_uri(), str(folder)], check=True)
    shutil.rmtree(folder / ".git")
    print(f"copy for the two agents: {folder}")


def sources(folder, rules):
    out, tex = [], sorted(p for p in folder.rglob("*") if p.suffix in (".tex", ".bib", ".sty", ".bbl"))
    body = "\n".join(p.read_text(encoding="utf-8", errors="replace") for p in tex)
    for path in tex:
        text, name = path.read_text(encoding="utf-8", errors="replace"), path.relative_to(folder)
        out += [f"{name}:{line}: {what}" for what, line in scan(text, rules)]
        if path.suffix == ".tex":
            lines = [n for n, x in enumerate(text.splitlines(), 1) if re.search(r"(?<!\\)%\s*\S", x)]
            if lines:
                out.append(f"{name}: {len(lines)} comments would be public, first in line {lines[0]}")
            out += [f"{name}:{line}: {what}" for what, line in scan(text, {"note to an author": r"\\(?:todo|fixme|note)\b|\bTODO\b"})]
    for path in sorted(p for p in folder.rglob("*") if p.is_file() and p not in tex):
        if path.stem not in body and path.name not in ("main.pdf", "00README.XXX", "00README.json"):
            out.append(f"{path.relative_to(folder)}: not used by the sources")
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("repo", type=pathlib.Path)
    ap.add_argument("--private", type=pathlib.Path)
    ap.add_argument("--try", dest="tries", nargs="+", default=[], metavar="COMMAND")
    ap.add_argument("--copy", type=pathlib.Path, metavar="DIR")
    ap.add_argument("--tex", type=pathlib.Path)
    args = ap.parse_args()
    repo, words = args.repo.resolve(), read_words(args.private)
    if args.private and args.private.resolve().is_relative_to(repo):
        print("note: the list of private words lies inside the repository; make sure it is not published")
    rules = SECRETS | TRACES | words
    with concurrent.futures.ProcessPoolExecutor(min(6, os.cpu_count() or 1)) as pool:
        names, now = files(repo, rules, pool)
        old, authors = history(repo, SECRETS | words, pool)
    current = {x.split(":")[0] for x in now}
    past = [f"{name}: {what}, in an earlier version (commit {commit})" for (name, what), commit in old.items() if name not in current]
    if git(repo, "status", "--porcelain").strip():
        now.insert(0, "changes are not committed: what is checked is not what would be published")
    groups = {"files": now, "history": past, "what has to be there": presence(repo, names)}
    if args.tex:
        groups["sources of the paper"] = sources(args.tex, rules)
    if args.tries:
        groups["fresh copy"] = attempt(repo, args.tries)
    if args.copy:
        export(repo, args.copy)
    for title, faults in groups.items():
        print(f"{'FAIL' if faults else 'ok  '} {title}", *(f"     {x}" for x in faults[:40]), sep="\n")
        if len(faults) > 40:
            print(f"     and {len(faults) - 40} more")
    print("note: the history names", "; ".join(sorted(authors)))
    if past:
        print("note: publish from a new repository with one commit; a secret that was ever pushed is replaced, not deleted")
    return 1 if any(groups.values()) else 0


if __name__ == "__main__":
    sys.exit(main())
