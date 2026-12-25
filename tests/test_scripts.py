"""Offline tests for the skill's scripts. check_citations needs the network
and is not tested here."""

import json
import pathlib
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

def test_claims_ledger_round_trip(tmp_path):
    tex = tmp_path / "related.tex"
    tex.write_text("Prior work uses caches \\cite{a,b}. This sentence cites nothing.\n")
    ledger = tmp_path / "ledger.json"

    r = run("check_claims.py", ledger, tex)
    assert r.returncode == 1
    assert "1 citing sentences, 1 to check" in r.stdout
    ident = r.stdout.split()[0]

    r = run("check_claims.py", ledger, tex, "--record", ident,
            "--verdict", "supported", "--evidence", "Sec. 2")
    assert r.returncode == 0
    assert json.loads(ledger.read_text())[ident]["keys"] == ["a", "b"]

    assert run("check_claims.py", ledger, tex).returncode == 0

    tex.write_text("Prior work uses large caches \\cite{a,b}.\n")
    assert run("check_claims.py", ledger, tex).returncode == 1
    run("check_claims.py", ledger, tex, "--prune")
    assert json.loads(ledger.read_text()) == {}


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
