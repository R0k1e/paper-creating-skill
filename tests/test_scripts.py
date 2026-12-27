"""Offline tests for the skill's scripts. The searches of check_citations are
replaced by canned answers, and check_tightness reads a canned TeX log."""

import argparse
import json
import pathlib
import re
import subprocess
import sys

import pymupdf
import pytest

SCRIPTS = pathlib.Path(__file__).parent.parent / "skills" / "paper-writing" / "scripts"


def run(name, *args):
    return subprocess.run([sys.executable, str(SCRIPTS / name), *map(str, args)],
                          capture_output=True, text=True, check=False)


# check_layers

def test_layers_clean(tmp_path):
    a = tmp_path / "abstract.tex"
    a.write_text("Agents fail when their instructions change. We measure how often, "
                 "and find that most failures come from stale state.\n")
    i = tmp_path / "intro.tex"
    i.write_text("We define \\emph{stale state} as state that no longer holds.\n")
    r = run("check_layers.py", a, i)
    assert r.returncode == 0, r.stdout


def test_layers_flags_math_numbers_and_citations(tmp_path):
    a = tmp_path / "abstract.tex"
    a.write_text("We set $k=3$ and get 12, 34 and 56 points \\cite{x}.\n")
    i = tmp_path / "intro.tex"
    i.write_text("Let $x$ be given.\n\\begin{equation} y = x \\end{equation}\n")
    r = run("check_layers.py", a, i)
    assert r.returncode == 1
    for needle in ("contains mathematics", "numbers", "contains a citation",
                   "introduction: mathematics", "displayed equation"):
        assert needle in r.stdout


# check_claims

def claims(tmp_path, text, *args, records=None):
    tex = tmp_path / "paper.tex"
    tex.write_text(text)
    (tmp_path / "numbers.tex").write_text("\\newcommand{\\NCats}{12}\n")
    base = ("check_claims.py", tmp_path / "ledger.json", tex, "--numbers", tmp_path / "numbers.tex", "--root", tmp_path)
    if records is not None:
        todo = json.loads(run(*base, "--list").stdout)
        assert len(todo) == len(records), todo
        (tmp_path / "new.json").write_text(json.dumps([{"id": t["id"], "verdict": "supported", **r} for t, r in zip(todo, records, strict=True)]))
        run(*base, "--merge", tmp_path / "new.json")
    return run(*base, *args)


def test_every_sentence_needs_a_basis_that_holds(tmp_path):
    text = "We saw \\NCats{} cats. Half of the cats sleep. Others found it too \\cite{a}."
    assert "3 sentences open" in claims(tmp_path, text).stdout
    good = [{"kind": "result", "basis": ["file: numbers.tex NCats"]}, {"kind": "result", "basis": ["$ echo 6 12 => 6 12"]},
            {"kind": "cited", "basis": ["work: a, Section 2"]}]
    r = claims(tmp_path, text, records=good)
    assert r.returncode == 0, r.stdout
    changed = claims(tmp_path, text.replace("Half", "Most")).stdout
    assert "1 sentences open" in changed and "not checked" in changed


@pytest.mark.parametrize(("record", "fault"), [
    ({"kind": "result", "basis": ["file: numbers.tex"]}, "typed by hand"),
    ({"kind": "result", "basis": ["$ echo 5 => 6"]}, "prints '5'"),
    ({"kind": "result", "basis": ["$ echo 6 => 6", "file: gone.csv"]}, "no such file"),
    ({"kind": "result", "basis": ["$ echo 6 => 6", "see: tab:gone"]}, "no such label"),
    ({"kind": "setup", "basis": []}, "rests on nothing"),
    ({"kind": "result", "basis": ["$ echo 6 => 6"], "verdict": "it is a third"}, "not supported"),
])
def test_a_weak_basis_is_reported(tmp_path, record, fault):
    r = claims(tmp_path, "Half of the cats sleep.", records=[record])
    assert r.returncode == 1 and fault in r.stdout, r.stdout


def test_headings_and_captions_are_sentences_too(tmp_path):
    text = "\\section{Cats sleep}\nThey do so.\n\\begin{figure}\\caption{\\textbf{Cats at rest.} Drawn from life.}\\label{fig:a}\\end{figure}\n"
    assert "4 sentences open" in claims(tmp_path, text).stdout


# check_figures

@pytest.fixture
def pdf_with_raster(tmp_path):
    path = tmp_path / "paper.pdf"
    doc = pymupdf.open()
    page = doc.new_page()
    page.insert_text((72, 72), "A page with a small raster image.", fontsize=10)
    pix = pymupdf.Pixmap(pymupdf.csRGB, pymupdf.IRect(0, 0, 20, 20), False)
    pix.clear_with(128)
    page.insert_image(pymupdf.Rect(72, 100, 372, 400), pixmap=pix)
    doc.save(path)
    return path


def test_figures_flags_low_resolution(pdf_with_raster):
    r = run("check_figures.py", pdf_with_raster)
    assert r.returncode == 1
    assert "dpi" in r.stdout.lower()


# check_layout

def test_layout_runs_on_a_pdf(pdf_with_raster):
    r = run("check_layout.py", pdf_with_raster)
    assert r.returncode in (0, 1), r.stderr


def test_a_few_words_alone_on_the_last_line_are_reported():
    import sys
    sys.path.insert(0, str(SCRIPTS))
    from check_layout import is_short
    for text, share in (("goes out.", 0.17), ("asked, says so.", 0.27), ("documents right.", 0.4), ("copy of the session.", 0.25)):
        assert is_short(text, share, 0.33), text
    for text, share in (("until the last round.", 0.4), ("decision ID make up 57% of them.", 0.3), ("three long words", 0.6)):
        assert not is_short(text, share, 0.33), text


# measure_sections

def test_sections_are_measured(tmp_path):
    path = tmp_path / "paper.pdf"
    doc = pymupdf.open()
    for number, title in ((1, "Introduction"), (2, "Results")):
        page = doc.new_page()
        page.insert_text((72, 80), f"{number} {title}", fontsize=12, fontname="hebo")
        page.insert_text((72, 110), "Body text.", fontsize=10)
    doc.new_page().insert_text((72, 80), "References", fontsize=12, fontname="hebo")
    doc.save(path)
    r = run("measure_sections.py", path)
    assert r.returncode == 0, r.stderr
    assert "Introduction" in r.stdout and "Results" in r.stdout
    assert "main text ends after 2.0 pages" in r.stdout


def _check(monkeypatch, entry, crossref=(), arxiv=None, s2=None, dblp=None):
    """check_entry with canned title searches; None stands for a service that does not answer."""
    monkeypatch.syspath_prepend(str(SCRIPTS))
    import check_citations as cc
    record = lambda t, a, y, src: {"title": t, "surname": a.split()[0], "authors": a.split(), "names": a.split(),
                                       "published": src in ("Crossref", "DBLP"), "year": y, "source": src, "venue": ""}
    build = lambda rows, src: None if rows is None else [record(*r, src) for r in rows]
    monkeypatch.setattr(cc, "crossref_title", lambda *_: build(crossref, "Crossref"))
    monkeypatch.setattr(cc, "s2_title", lambda *_: build(s2, "Semantic Scholar"))
    monkeypatch.setattr(cc, "dblp_title", lambda *_: build(dblp, "DBLP"))
    monkeypatch.setattr(cc, "openreview_title", lambda *_: None if dblp is None else [])
    monkeypatch.setattr(cc, "arxiv_query", lambda *_, **__: None if arxiv is None else dict(enumerate(build(arxiv, "arXiv"))))
    unavailable = set()
    return cc.check_entry(entry, {}, {}, unavailable), cc.UNCONFIRMED in unavailable


PER = {"title": "Prioritized Experience Replay", "author": "Schaul, Tom and Quan, John", "booktitle": "ICLR", "year": "2016"}
SIMILAR = [("Actor Prioritized Experience Replay", "saglam", 2023)]


def test_a_similar_title_by_others_is_not_the_record(monkeypatch):
    assert _check(monkeypatch, PER, SIMILAR) == ([], True)  # the rest do not answer: unconfirmed, no problem
    assert _check(monkeypatch, PER, SIMILAR, [("Prioritized Experience Replay", "schaul quan", 2015)], []) == ([], False)
    assert _check(monkeypatch, PER, SIMILAR, [], [], [("Prioritized Experience Replay", "schaul quan", 2016)]) == ([], False)


def test_the_right_author_wins_over_a_namesake(monkeypatch):
    vae = {"title": "Auto-Encoding Variational Bayes", "author": "Kingma, Diederik P.", "year": "2014"}
    rows = [("Auto-Encoding Variational Bayes", "chen", 2024)], [("Auto-Encoding Variational Bayes", "kingma", 2013)]
    assert _check(monkeypatch, vae, *rows, []) == ([], False)


def test_invented_and_misattributed_works_are_still_reported(monkeypatch):
    problems, _ = _check(monkeypatch, PER, SIMILAR, [], [], [])
    assert "not found in any database" in problems[0]
    wrong = {**PER, "author": "Nobody, Ann"}
    problems, _ = _check(monkeypatch, wrong, SIMILAR, [("Prioritized Experience Replay", "schaul quan", 2015)], [], [])
    assert "by others" in problems[0] and "schaul" in problems[0]


LOG = r"""COLUMN 200.0pt LINE 12.0pt HEIGHT 600.0pt
Completed box being shipped out [1]
\vbox(700.0+0.0)x450.0
.\vbox(600.0+0.0)x200.0
..\vbox(600.0+0.0)x200.0, glue set 3.0
...\hbox(7.0+2.0)x200.0, glue set 0.1 []
...\write1{a long line that TeX
breaks here}
...\glue(\parskip) 0.0 plus 1.0
...\glue 12.0 plus 9.0 minus 2.0
...\glue -12.0 plus -2.0 minus -2.0
...\vbox(300.0+0.0)x200.0
....\hbox(7.0+2.0)x200.0 []
....\hbox(7.0+2.0)x200.0 []
...\hbox(7.0+2.0)x200.0, glue set 0.1 []
.\vbox(600.0+0.0)x200.0
..\hbox(7.0+2.0)x200.0 []
..\hbox(7.0+2.0)x200.0 []

"""


def test_tightness_adds_up_the_stretched_space(monkeypatch):
    monkeypatch.syspath_prepend(str(SCRIPTS))
    import check_tightness as ct
    found = list(ct.columns(LOG))
    assert [(p, c, round(n, 2)) for p, c, n, _ in found] == [(1, 1, 2.0), (1, 2, 0)]
    assert round(found[0][3]["parskip"], 2) == 0.25


def test_the_published_author_list_decides(monkeypatch):
    title = "A Study of Things"
    preprint, published = [(title, "adler moreau okafor", 2024)], [(title, "moreau adler okafor silva", 2025)]
    cited = {"title": title, "author": "Adler, A. and Moreau, B. and Okafor, C.", "booktitle": "ACL", "year": "2025"}
    problems, _ = _check(monkeypatch, cited, [], preprint, [], published)
    assert "published version in DBLP" in problems[0] and "missing: silva" in problems[0]
    assert "moreau and adler and okafor and silva" in problems[0]
    arxiv = {**cited, "booktitle": "", "journal": "arXiv preprint arXiv:2401.00001"}
    monkeypatch.setattr("check_citations.arxiv_id", lambda e: None)
    assert _check(monkeypatch, arxiv, [], preprint, [], published) == ([], False)
    cut = {**cited, "author": "Moreau, B. and Adler, A. and others"}
    assert _check(monkeypatch, cut, [], preprint, [], published) == ([], False)


def test_what_changed_in_an_author_list_is_named(monkeypatch):
    monkeypatch.syspath_prepend(str(SCRIPTS))
    import check_citations as cc
    record = {"authors": ["ann moreau", "ben adler", "cy okafor"]}
    assert cc.compare_authors(["moreau", "adler", "okafor"], False, record) == []
    assert cc.compare_authors(["adler", "moreau", "okafor"], False, record) == ["the order differs"]
    assert "changed name" in cc.compare_authors(["moreau", "adler", "silva"], False, record)[0]
    assert cc.compare_authors(["moreau", "adler"], False, record) == ["missing: cy okafor"]
    assert cc.compare_authors([cc.first_surname('M{\\"u}ller, Eva')], False, {"authors": ["eva mueller"]}) == []


def test_a_venue_year_later_than_the_preprint(monkeypatch):
    arxiv = [("Prioritized Experience Replay", "schaul quan", 2015)]
    assert _check(monkeypatch, {**PER, "year": "2017"}, [], arxiv, [], []) == ([], False)
    assert "year 2012" in _check(monkeypatch, {**PER, "year": "2012"}, [], arxiv, [], [])[0][0]


def test_the_venue_page_beats_the_preprint(monkeypatch):
    monkeypatch.syspath_prepend(str(SCRIPTS))
    import check_citations as cc
    page = ('<meta name="citation_title" content="A Study of Things"><meta content="Moreau, Ann" name=citation_author>'
            '<meta name="citation_author" content="Ben Adler"><meta name="citation_publication_date" content="2025">')
    monkeypatch.setattr(cc, "fetch", lambda *_, **__: {"status": 200, "body": page})
    entry = {"title": "A Study of Things", "author": "Moreau, Ann and Adler, Ben", "booktitle": "NeurIPS", "year": "2025",
             "url": "https://proceedings.example.org/1"}
    preprint = [("A Study of Things", "moreau adler okafor", 2024)]
    assert _check(monkeypatch, entry, [], preprint, [], []) == ([], False)
    del entry["url"]  # only the preprint is known: a note, not a problem
    assert _check(monkeypatch, entry, [], preprint, [], [])[0] == []


def test_openreview_counts_accepted_papers_only(monkeypatch):
    monkeypatch.syspath_prepend(str(SCRIPTS))
    import check_citations as cc
    note = lambda venue, names: {"content": {"title": {"value": "T"}, "authors": {"value": names}, "venue": {"value": venue}}}
    data = {"notes": [note("NeurIPS 2025 poster", ["Ann Moreau"]), note("Submitted to ICLR 2025", ["B C"]),
                      note("CoRR 2024", ["B C"]), note("ICLR 2025", None), {"content": {}}]}
    assert [(c["year"], c["authors"]) for c in cc.openreview_records(data)] == [(2025, ["ann moreau"])]


def test_icons_refuse_restrictive_licences_and_record_the_source(monkeypatch, tmp_path):
    monkeypatch.syspath_prepend(str(SCRIPTS))
    import icons
    info = {"name": "Set", "author": {"url": "https://example.org"}, "license": {"spdx": "MIT"}}
    svg = '<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 8 8"><path fill="#f00" d="M0 0h8v8z"/></svg>'
    monkeypatch.setattr(icons, "fetch", lambda path: json.dumps({"set": info}) if "collections" in path else svg)
    args = argparse.Namespace(name="set:robot", save="agent", out=tmp_path, color=None, swap=["f00=00f"])
    icons.get(args)
    icons.get(args)  # a second time replaces the line
    assert (tmp_path / "SOURCES.md").read_text().count("| agent | set:robot, recoloured") == 1
    assert "#00f" in (tmp_path / "agent.svg").read_text()
    page = pymupdf.open(tmp_path / "agent.pdf")[0]
    assert page.get_drawings() and not page.get_images()
    info["license"]["spdx"] = "CC-BY-SA-4.0"
    with pytest.raises(SystemExit, match="permissive"):
        icons.get(args)


def test_figure_set_check_sees_small_and_cut_text(monkeypatch, tmp_path):
    monkeypatch.syspath_prepend(str(SCRIPTS))
    import build_figures
    doc = pymupdf.open()
    page = doc.new_page(width=200, height=100)
    page.insert_text((10, 20), "fits well", fontsize=8)
    assert build_figures.check(_saved(doc, tmp_path))[2] == []
    page.insert_text((10, 40), "tiny", fontsize=5)
    page.insert_text((170, 60), "runs over the edge", fontsize=8)
    problems = " ".join(build_figures.check(_saved(doc, tmp_path))[2])
    assert "5.0 pt: tiny" in problems and "over the edge: runs over" in problems


def _saved(doc, folder):
    path = folder / f"{len(list(folder.iterdir()))}.pdf"
    doc.save(path)
    return path


def test_figure_kit_is_consistent():
    kit = SCRIPTS.parent / "assets" / "figures"
    css = (kit / "style.css").read_text(encoding="utf-8")
    for page in kit.glob("*.html"):
        text = page.read_text(encoding="utf-8")
        assert 'href="style.css"' in text and 'src="fit.js"' in text and "The sentence:" in text, page.name
        for name in re.findall(r"var\((--[\w-]+)\)", text + css):
            assert f"{name}:" in css, f"{page.name}: {name}"


def _tiny_paper(folder, reader_says, expect, extra=None):
    """A one-page paper, a reader that always gives one answer, and a grader that quotes it honestly."""
    import json



    doc = pymupdf.open()
    page = doc.new_page()
    page.insert_text((72, 80), "Cats Sleep Most of the Day", fontsize=18)
    page.insert_text((72, 120), "We watch cats and count how long they sleep in a day.", fontsize=10)
    doc.save(folder / "main.pdf")
    (folder / "reader.py").write_text(f"import sys; sys.stdin.read(); print({reader_says!r})")
    (folder / "grader.py").write_text(
        "import json, re, sys\n"
        "t = sys.stdin.read(); a = t.split('=== ANSWER OF READER 1 ===')[1].split('===')[0].strip()\n"
        "ps = re.findall(r'(?m)^(\\d+)\\. (.*)$', t.split('POINTS')[-1].split('===')[0])\n"
        "print(json.dumps({'points': [{'point': int(n), 'quotes': [p if p in a else ''] * 2} for n, p in ps], 'unclear': []}))\n"
    )
    config = {"pdf": "main.pdf", "expect": expect, "checks": [["check_figures.py", "{pdf}"], ["check_claims.py", "claims.json", "main.tex"]],
              "skipped": {f"check_{x}.py": "not a LaTeX paper" for x in ("layout", "tightness", "template", "traces", "citations", "needed")}, **(extra or {})}
    (folder / "main.tex").write_text("")
    config["reader"] = f"{sys.executable} {folder / 'reader.py'}"
    config["grader"] = f"{sys.executable} {folder / 'grader.py'}"
    (folder / "review.json").write_text(json.dumps(config))
    return folder / "review.json"


def _run(script, *args):
    done = subprocess.run([sys.executable, str(SCRIPTS / script), *map(str, args)], capture_output=True, text=True, check=False)
    return done.returncode, done.stdout + done.stderr


def test_cold_read_passes_only_what_the_reader_said(tmp_path):
    config = _tiny_paper(tmp_path, "cats sleep most of the day", {"title": ["cats sleep"]})
    assert _run("cold_read.py", config, "--check")[0] == 1  # nothing has been read yet
    assert _run("cold_read.py", config)[0] == 0
    assert _run("cold_read.py", config, "--check")[0] == 0
    config = _tiny_paper(tmp_path, "cats sleep most of the day", {"title": ["dogs bark"]})
    code, out = _run("cold_read.py", config)
    assert code == 1 and "dogs bark" in out and "no longer expected: cats sleep" in out


def test_a_missed_detail_does_not_fail_and_numbers_come_from_the_paper(tmp_path):
    (tmp_path / "numbers.tex").write_text("\\newcommand{\\Hours}{$15$}\n")
    says = "cats sleep 15 hours"
    code, out = _run("cold_read.py", _tiny_paper(tmp_path, says, {"title": ["cats sleep {{Hours}} hours", "detail: mostly at noon"]}, {"numbers": "numbers.tex"}))
    assert code == 0 and "not taken in by reader 1, 2 of 2: detail: mostly at noon" in out
    code, out = _run("cold_read.py", _tiny_paper(tmp_path, says, {"title": ["cats sleep {{Days}} days"]}, {"numbers": "numbers.tex"}))
    assert code == 1 and "Days" in out


def test_traces_of_how_the_work_came_about(monkeypatch):
    monkeypatch.syspath_prepend(str(SCRIPTS))
    import check_traces

    bad = ["The test first covered 24 of them, two per project.", "The items come from earlier sessions of all agents.",
           "We later extended the sample to all documents.", "We reran the sessions with web access off."]
    good = ["The agent first drafts the document and later extends it.", "Each script is run twice per agent.",
            "An earlier version of the note confused a customer.", "We then ask the copy about each item."]
    assert check_traces.traces(bad) == bad and check_traces.traces(good) == []
    assert check_traces.traces(bad[3:], ["reran the sessions"]) == []


def test_cold_read_result_is_stale_after_an_edit(tmp_path):


    config = _tiny_paper(tmp_path, "cats sleep most of the day", {"title": ["cats sleep"]})
    assert _run("cold_read.py", config)[0] == 0
    doc = pymupdf.open()
    doc.new_page().insert_text((72, 80), "Cats Hardly Ever Sleep", fontsize=18)
    doc.save(tmp_path / "main.pdf")
    code, out = _run("cold_read.py", config, "--check")
    assert code == 1 and "changed since it was read" in out


def test_check_all_does_not_take_the_writers_word(tmp_path):
    import json

    config = _tiny_paper(tmp_path, "cats sleep most of the day", {"title": ["cats sleep"]})
    _run("cold_read.py", config)
    assert "no review has been recorded" in _run("check_all.py", config)[1]
    entry = {"where": "Section 1", "fault": "count how long they sleep", "problem": "vague", "status": "fixed"}
    (tmp_path / "findings.json").write_text(json.dumps([entry]))
    code, out = _run("check_all.py", config)
    assert code == 1 and "the words are still there" in out
    (tmp_path / "findings.json").write_text(json.dumps([{**entry, "fault": "gone words"}]))
    code, out = _run("check_all.py", config)
    assert "look up the rules of this venue" in out and "FAIL findings" in out
    config.write_text(json.dumps({**json.loads(config.read_text()), "main_pages": 9, "venue": {"name": "Any", "rules": "https://example.org", "checked": "2026-01-01"}}))
    code, out = _run("check_all.py", config)
    assert "ok   findings, brief and venue" in out and "ok   cold_read.py" in out


def test_check_all_names_a_check_that_nobody_runs(tmp_path):
    config = _tiny_paper(tmp_path, "cats sleep most of the day", {"title": ["cats sleep"]}, {"skipped": {"check_layout.py": "a poster", "check_traces.py": " "}})
    code, out = _run("check_all.py", config)
    assert code == 1 and "no check_tightness.py" in out and "no check_traces.py" in out and "no check_layout.py" not in out


def test_check_all_holds_the_paper_to_the_brief(tmp_path):
    (tmp_path / "brief.md").write_text("## B1: Cats sleep\n- decided: author, 2026-01-01\n- never say: count how long\n")
    config = _tiny_paper(tmp_path, "cats sleep most of the day", {"title": ["cats sleep"]}, {"brief": "brief.md"})
    assert "must not be in the paper: count how long" in _run("check_all.py", config)[1]


def test_cold_read_hands_over_the_pdf_itself(tmp_path):
    config = _tiny_paper(tmp_path, "cats sleep most of the day", {"summary": ["cats sleep"]})
    (tmp_path / "reader.py").write_text(
        "import pathlib, sys\npath = sys.stdin.read().split()[-1]\n"
        "print('cats sleep' if pathlib.Path(path).read_bytes()[:4] == b'%PDF' else 'nothing')")
    code, out = _run("cold_read.py", config)
    assert code == 0, out


@pytest.mark.parametrize(("extra", "code"), [([], 1), (["--by-hand", "a: the book itself"], 0)])
def test_an_unconfirmed_reference_does_not_pass_in_silence(monkeypatch, tmp_path, extra, code):
    monkeypatch.syspath_prepend(str(SCRIPTS))
    import check_citations as cc
    bib = tmp_path / "r.bib"
    bib.write_text("@book{a,\n title = {A Rare Book},\n author = {Doe, Jane},\n year = {1950}\n}\n")
    monkeypatch.setattr(cc, "arxiv_lookup_batches", lambda *_: {})
    monkeypatch.setattr(cc, "check_entry", lambda _e, _c, _i, unavailable: unavailable.add(cc.UNCONFIRMED) or [])
    monkeypatch.setattr(sys, "argv", ["check_citations.py", str(bib), *extra])
    with pytest.raises(SystemExit) as done:
        cc.main()
    assert done.value.code == code


def test_sections_of_a_one_column_paper_with_plain_headings(tmp_path):
    doc = pymupdf.open()
    for heads in (["1 INTRODUCTION", "2 METHOD"], ["3 RESULTS", "REFERENCES"]):
        page = doc.new_page()
        for i, head in enumerate(heads):
            page.insert_text((72, 80 + 330 * i), head, fontsize=13, fontname="tiro")
            for k in range(15):
                page.insert_text((72, 100 + 330 * i + 14 * k), "Cats sleep for most of the day, and nobody has counted for how long they do.", fontsize=10, fontname="tiro")
    doc.save(tmp_path / "one.pdf")
    code, out = _run("measure_sections.py", tmp_path / "one.pdf")
    assert code == 0 and "1 of 1 papers read" in out
    assert [line.split()[-1] for line in out.splitlines() if "%" in line] == ["INTRODUCTION", "METHOD", "RESULTS"], out


def test_layout_abstract_cut_up_by_line_numbers(tmp_path):

    doc = pymupdf.open()
    page = doc.new_page()
    page.insert_text((150, 100), "Abstract", fontsize=12)
    rows = ["the quick brown fox jumps over the lazy dog"] * 7 + ["more."]
    for i, row in enumerate(rows):
        page.insert_text((88, 130 + 12 * i), row, fontsize=10)
        page.insert_text((12, 130 + 12 * i), f"{i:03}", fontsize=8)
    for i in range(30):
        page.insert_text((70, 260 + 14 * i), "the body of the paper runs on in lines like this one here", fontsize=11)
    pdf = tmp_path / "a.pdf"
    doc.save(pdf)
    out = subprocess.run([sys.executable, str(SCRIPTS / "check_layout.py"), str(pdf)], capture_output=True, text=True, check=False).stdout
    assert "abstract: 'more.'" in out


def test_a_section_ends_where_the_next_begins(tmp_path):
    from cold_read import Paper
    doc = pymupdf.open()
    page = doc.new_page()
    y = 60
    for number, title in (("1", "Introduction"), ("2", "Method"), ("2.1", "Last part"), ("3", "Results")):
        size = 11 if "." in number else 14
        page.insert_text((60, y), number, fontsize=size)
        page.insert_text((85, y), title, fontsize=size)
        for i in range(4):
            page.insert_text((60, y + 20 + 13 * i), f"words of {title.lower()} that run on for a while", fontsize=11)
        y += 110
    path = tmp_path / "s.pdf"
    doc.save(path)
    paper = Paper(path, {})
    assert "words of introduction" in paper.section("Introduction") and "method" not in paper.section("Introduction")
    assert "words of last part" in paper.section("Last part") and "results" not in paper.section("Last part").lower()


def test_flow_faults():
    from check_flow import chain, judge_chain, judge_readers, sentences
    assert len(sentences("One thing holds (Smith et al. 2020). Does it? It does, by 3.5 points.")) == 3
    assert chain("## Chain of the abstract\n1. a\n2. b\n\n## Next\n1. c\n", "abstract") == ["a", "b"]
    rows = ["s1", "s2", "s3"]
    out = judge_chain(["a", "b", "c"], rows, [{"links": [[1, 1], [2, 0], [3, 2]]}, {"links": [[1, 1], [2, 0], [3, 2]]}])
    assert out == ["serves no link of the chain: s2", "no sentence for link 3: c"]
    assert "order" in judge_chain(["a", "b"], rows[:2], [{"links": [[1, 2], [2, 1]]}] * 2)[0]
    one, two = {"abrupt": [{"sentence": 3, "why": "x"}]}, {"abrupt": [{"sentence": 3, "why": "y"}], "idle": [{"sentence": 1}]}
    faults, notes = judge_readers(rows, [one, two, {}])
    assert faults == ["comes from nowhere, say 2 of 3: s3 (x)"] and len(notes) == 1


def test_a_sentence_most_readers_would_strike_fails_until_it_changes(tmp_path):
    import json

    tex = tmp_path / "main.tex"
    body = "\\begin{document}\nCats sleep a lot.\n\\section{Setup}\nWe watched ten cats. %s\n\\end{document}\n"
    tex.write_text(body % "No cat ran away.")
    # strikes the sentence about running away, whatever its number, and counts how often it is asked
    (tmp_path / "reader.py").write_text(
        "import json, pathlib, re, sys\n"
        f"open({str(tmp_path / 'asked')!r}, 'a').write('x')\n"
        "n = re.findall(r'(?m)^(\\d+)\\. No cat', sys.stdin.read())\n"
        "print(json.dumps({'idle': [{'sentence': int(x), 'why': 'nothing went wrong'} for x in n], 'doubt': []}))\n")
    config = tmp_path / "review.json"
    config.write_text(json.dumps({"reader": f"{sys.executable} {tmp_path / 'reader.py'}"}))
    assert "not read" in _run("check_needed.py", config, tex, "--check")[1]
    code, out = _run("check_needed.py", config, tex)
    assert code == 1 and "could go, say 5 of 5 (nothing went wrong)" in out and "main.tex:4" in out and "1 problems" in out
    asked = len((tmp_path / "asked").read_text())
    assert asked == 10 and _run("check_needed.py", config, tex)[0] == 1 and len((tmp_path / "asked").read_text()) == asked
    config.write_text(json.dumps({**json.loads(config.read_text()), "needed": [{"words": "No cat", "why": "the venue asks"}]}))
    code, out = _run("check_needed.py", config, tex, "--check")
    assert code == 0 and "kept: the venue asks" in out
    tex.write_text(body % "")
    assert _run("check_needed.py", config, tex, "--check")[0] == 0
