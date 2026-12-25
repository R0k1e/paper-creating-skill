"""check_template.py with a made-up venue: nothing in it may depend on a real one."""

import pathlib
import subprocess
import sys

import pytest

SCRIPT = pathlib.Path(__file__).parent.parent / "skills" / "paper-writing" / "scripts" / "check_template.py"
HEAD = "\\documentclass[10pt]{article}\n\\usepackage[review]{venue}\n"


@pytest.fixture
def folders(tmp_path):
    official, paper = tmp_path / "official", tmp_path / "paper"
    for folder in (official, paper):
        folder.mkdir()
        (folder / "venue.sty").write_text("% style\n")
    (official / "example.tex").write_text(HEAD + "\\begin{document}\\end{document}")
    return official, paper


def check(folders, tex, *args):
    official, paper = folders
    (paper / "main.tex").write_text(tex)
    done = subprocess.run([sys.executable, str(SCRIPT), str(paper / "main.tex"), "--official", str(official), *args],
                          capture_output=True, text=True, check=False)
    return done.returncode, done.stdout + done.stderr


def test_an_untouched_template_and_a_setting_on_one_table(folders):
    code, out = check(folders, HEAD + "\\begin{document}\\begin{table}\\setlength\\tabcolsep{2pt}\\small x\\end{table}\n% \\linespread{0.9}\n\\end{document}",
                      "--loads", "[review]{venue}")
    assert code == 0, out


@pytest.mark.parametrize(("line", "said"), [
    ("\\linespread{0.95}", "line spacing"), ("\\setlength{\\textfloatsep}{4pt}", "page-wide length"),
    ("\\usepackage[margin=1in]{geometry}", "changes the layout"), ("\\titlespacing*{\\section}{0pt}{2pt}{2pt}", "every element of a kind")])
def test_settings_that_squeeze_every_page(folders, line, said):
    code, out = check(folders, HEAD + line + "\n\\begin{document}x\\end{document}")
    assert code == 1 and said in out and "main.tex:3" in out


def test_a_changed_style_another_class_and_a_missing_option(folders):
    (folders[1] / "venue.sty").write_text("% style\n\\textheight=30cm\n")
    code, out = check(folders, HEAD.replace("10pt", "9pt").replace("[review]", ""), "--loads", "[review]{venue}")
    assert code == 1
    for part in ("differs from the official", "is not that of an official example", "does not load [review]"):
        assert part in out


def test_the_template_of_another_venue(folders):
    code, out = check(folders, HEAD.replace("venue", "other"))
    assert code == 1 and "loads none of the official styles" in out
