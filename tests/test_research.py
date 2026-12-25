"""Offline tests for the research skill: readers and judge are canned commands."""

import json
import pathlib
import subprocess
import sys

SCRIPTS = pathlib.Path(__file__).parent.parent / "skills" / "paper-research" / "scripts"
CLAIMS = """## Q1: Do cats sleep more than dogs?
- who cares: cat owners
- real case: my cat
- expected: yes
- stop if: no difference in ten pairs
- decided: author, 2026-01-01

## C1: Cats sleep longer than dogs
- status: supported
- main: yes
- doubt: old cats only
- test: ten pairs of one age
- holds if: longer in most pairs
- fails if: equal
- runs: R1
- evidence: table.csv
- number: 15.2 = python3 value.py
- ruled out: age
- insight: it is not age
"""
RUNS = """## R1: ten pairs
- for: C1
- date: 2026-01-02
- setting: camera, one week
- command: python3 watch.py
- data: raw
- status: done
- result: 15.2 hours against 11
"""
RELATED = """## S1: sleep of pets
- terms: cat sleep
- where: library
- date: 2026-01-01

## W1: Doe 2020
- link: https://example.org
- role: closest
- does: watches cats
- does not: watch dogs
- quote: "only cats" (Section 2)

## W2: guess by owners
- link: https://example.org/2
- role: baseline
- used: yes, it is free
"""
BRIEF = """## B1: Cats outsleep dogs at every age
- decided: author, 2026-02-01
- candidate: Cats are lazy (not measured)
- findings: C1
- closest: W1
- difference: pairs
- weakness: ten pairs
- leave out: the first camera
"""


def project(tmp_path):
    folder = tmp_path / "research"
    folder.mkdir()
    for name, text in (("claims", CLAIMS), ("runs", RUNS), ("related", RELATED), ("decisions", ""), ("brief", BRIEF)):
        (folder / f"{name}.md").write_text(text)
    (tmp_path / "raw").mkdir()
    (tmp_path / "raw" / "1.txt").write_text("15.2")
    (tmp_path / "table.csv").write_text("animal,hours\ncat,15.2\ndog,11\n")
    (tmp_path / "value.py").write_text("print(15.21)")
    return folder


def run(script, *args):
    done = subprocess.run([sys.executable, str(SCRIPTS / script), *map(str, args)], capture_output=True, text=True, check=False)
    return done.returncode, done.stdout + done.stderr


def agents(tmp_path, verdict, quote):
    (tmp_path / "reader.py").write_text(
        "import sys; t = sys.stdin.read(); assert 'Cats sleep longer' not in t; print('SHOWS: cats rest more than dogs')")
    reply = {"readers": [{"verdict": verdict, "quote": quote, "excess": ""}] * 2, "rivals": []}
    (tmp_path / "judge.py").write_text(f"print({json.dumps(reply)!r})")
    return "--reader", f"{sys.executable} {tmp_path}/reader.py", "--judge", f"{sys.executable} {tmp_path}/judge.py"


def test_complete_record_is_handed_over_only_after_all_checks(tmp_path):
    folder = project(tmp_path)
    code, out = run("check_research.py", folder)
    assert code == 1 and "no fingerprint" in out
    code, out = run("check_research.py", folder, "--seal", "R1")
    assert code == 0, out
    code, out = run("check_research.py", folder, "--handoff")
    assert code == 1 and "not been read blind" in out and "1 of 1 numbers" in out
    assert run("blind_read.py", folder, *agents(tmp_path, "supports", "cats rest more than dogs"))[0] == 0
    code, out = run("check_research.py", folder, "--handoff")
    assert code == 0, out


def test_changed_data_and_numbers_are_found(tmp_path):
    folder = project(tmp_path)
    run("check_research.py", folder, "--seal", "R1")
    (tmp_path / "raw" / "1.txt").write_text("99")
    (tmp_path / "value.py").write_text("print(14.9)")
    code, out = run("check_research.py", folder, "--numbers")
    assert code == 1 and "changed since they were sealed" in out and "now gives 14.9" in out


def test_unknown_is_a_gap_and_a_dangling_run_is_found(tmp_path):
    folder = project(tmp_path)
    (folder / "runs.md").write_text(RUNS.replace("camera, one week", "unknown").replace("## R1", "## R2"))
    out = run("check_research.py", folder)[1]
    assert "R2: no `setting`" in out and "names R1, which is not there" in out


def test_blind_read_reports_overclaiming_and_goes_stale(tmp_path):
    folder = project(tmp_path)
    code, out = run("blind_read.py", folder, *agents(tmp_path, "weaker", "cats rest more than dogs"))
    assert code == 1 and "weaker" in out
    assert "not backed" in run("blind_read.py", folder, *agents(tmp_path, "supports", "words nobody said"))[1]
    run("blind_read.py", folder, *agents(tmp_path, "supports", "cats rest more than dogs"))
    assert run("blind_read.py", folder, "--check")[0] == 0
    (folder / "claims.md").write_text(CLAIMS.replace("Cats sleep longer than dogs", "All cats sleep longer"))
    code, out = run("blind_read.py", folder, "--check")
    assert code == 1 and "changed since it was read" in out
