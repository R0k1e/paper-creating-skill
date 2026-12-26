"""Offline tests of paper-launch: small repositories and pieces, readers replaced by scripts."""

import json
import pathlib
import subprocess
import sys

import pymupdf
import pytest

SCRIPTS = pathlib.Path(__file__).parent.parent / "skills" / "paper-launch" / "scripts"
KEY = "sk-" + "a1B2" * 8


def run(name, *args):
    done = subprocess.run([sys.executable, str(SCRIPTS / name), *map(str, args)], capture_output=True, text=True, check=False)
    return done.returncode, done.stdout + done.stderr


def commit(repo, files):
    for name, text in files.items():
        (repo / name).write_text(text)
    git = ["git", "-C", str(repo), "-c", "user.name=A", "-c", "user.email=a@example.org"]
    subprocess.run([*git, "add", "-A"], check=True)
    subprocess.run([*git, "commit", "-qm", "x"], check=True)


@pytest.fixture
def repo(tmp_path):
    folder = tmp_path / "repo"
    folder.mkdir()
    subprocess.run(["git", "init", "-q", str(folder)], check=True)
    commit(folder, {"README.md": "# Cats\n[use](run.py)\n", "LICENSE": "MIT", "CITATION.cff": "title: Cats", "run.py": "print('cats')\n"})
    return folder


def test_a_clean_repository_passes_and_runs_in_a_fresh_copy(repo):
    code, out = run("check_release.py", repo, "--try", f"{sys.executable} run.py")
    assert code == 0, out
    code, out = run("check_release.py", repo, "--try", f"{sys.executable} missing.py")
    assert code == 1 and "failed" in out


def test_a_key_is_found_also_in_the_history_and_never_printed(repo):
    commit(repo, {"run.py": f"key = '{KEY}'\n"})
    code, out = run("check_release.py", repo)
    assert code == 1 and "run.py:1" in out and KEY not in out
    commit(repo, {"run.py": "print('cats')\n"})
    code, out = run("check_release.py", repo)
    assert code == 1 and "in an earlier version" in out and KEY not in out


def test_private_words_home_folders_and_dead_links(repo, tmp_path):
    words = tmp_path / "words.txt"
    words.write_text("Project Nimbus\n")
    commit(repo, {"log.txt": "at /Users/jane/work\nfor project nimbus\n", "README.md": "[data](data/all.csv) TODO\n"})
    code, out = run("check_release.py", repo, "--private", words)
    assert code == 1
    for part in ("log.txt:1: path into a home folder", "log.txt:2: private word no. 1", "links to data/all.csv", "unfinished"):
        assert part in out
    assert "nimbus" not in out.lower()


def test_invented_addresses_pass_and_a_real_one_is_named_once(repo):
    commit(repo, {"log.txt": "to ann@shop.example and BEN@SHOP.EXAMPLE\n"})
    assert run("check_release.py", repo)[0] == 0
    commit(repo, {"log.txt": "to ann@shop.com\n" * 3})
    code, out = run("check_release.py", repo)
    assert code == 1 and out.count("e-mail address") == 1 and "3 times" in out


def test_private_words_in_a_commit_message_are_found(repo, tmp_path):
    words = tmp_path / "words.txt"
    words.write_text("Nimbus\n")
    git = ["git", "-C", str(repo), "-c", "user.name=A", "-c", "user.email=a@example.org"]
    subprocess.run([*git, "commit", "-qm", "cats\n\nas asked by Nimbus", "--allow-empty"], check=True)
    code, out = run("check_release.py", repo, "--private", words)
    assert code == 1 and "commit message: private word no. 1" in out


def test_the_copy_for_the_agents_has_no_history(repo, tmp_path):
    (repo / "secret-notes.txt").write_text("not committed")
    _, out = run("check_release.py", repo, "--copy", tmp_path / "copy")
    assert "copy for the two agents" in out
    assert sorted(p.name for p in (tmp_path / "copy").iterdir()) == ["CITATION.cff", "LICENSE", "README.md", "run.py"]
    code, out = run("check_release.py", repo, "--copy", tmp_path / "copy")
    assert code == 1 and "name a new folder" in out


def test_comments_in_the_sources_of_the_paper(repo, tmp_path):
    tex = tmp_path / "tex"
    tex.mkdir()
    (tex / "main.tex").write_text("Cats sleep 50\\% of the day. % reviewer 2 will hate this\n")
    (tex / "old.pdf").write_bytes(b"x")
    code, out = run("check_release.py", repo, "--tex", tex)
    assert code == 1 and "1 comments would be public" in out and "old.pdf: not used" in out


def launch(tmp_path, readme, reader="cats sleep"):
    doc = pymupdf.open()
    doc.new_page().insert_text((72, 90), "Cats sleep 50% of the day, 1,200 cats.")
    doc.save(tmp_path / "main.pdf")
    (tmp_path / "README.md").write_text(readme)
    (tmp_path / "reader.py").write_text(f"import sys; sys.stdin.read(); print({reader!r})")
    (tmp_path / "grader.py").write_text(
        "import json, re, sys\nt = sys.stdin.read(); points = re.findall(r'(?m)^\\d+\\. (.+)$', t.split('POINTS')[1].split('=== ANSWER')[0])\n"
        "print(json.dumps({'points': [{'point': i, 'quotes': ['cats sleep' if 'cats' in p and 'cats sleep' in t.split('=== ANSWER')[1] else ''] * 2} for i, p in enumerate(points, 1)], 'unclear': []}))")
    config = {"paper": "main.pdf", "decided": "author, 2026-01-01", "name": "Cat Naps", "sentence": "Cats sleep.", "never say": ["always"],
              "reader": f"{sys.executable} {tmp_path / 'reader.py'}", "grader": f"{sys.executable} {tmp_path / 'grader.py'}",
              "pieces": {"readme": {"file": "README.md", "expect": ["cats sleep much"]}}}
    path = tmp_path / "launch.json"
    path.write_text(json.dumps(config))
    return path


def test_a_piece_that_agrees_with_the_paper_and_is_understood(tmp_path):
    path = launch(tmp_path, "# Cat Naps\n1200 cats sleep 50% of the day.\n")
    assert run("check_launch.py", path, "--check")[0] == 1  # unread
    code, out = run("check_launch.py", path)
    assert code == 0 and "ready" in out, out
    (tmp_path / "README.md").write_text("# Cat Naps\nCats sleep.\n")
    code, out = run("check_launch.py", path, "--check")
    assert code == 1 and "not read in its present form" in out


def test_a_piece_that_says_more_than_the_paper(tmp_path):
    code, out = run("check_launch.py", launch(tmp_path, "# Naps\nCats always sleep 70% of the day.\n", "dogs"))
    assert code == 1
    for part in ("does not name it", "not in the paper: 70%", "must not be said: always", "not taken in by 2 readers"):
        assert part in out, out


def test_the_example_clip_can_be_moved_in_time():
    text = (SCRIPTS.parent / "assets" / "clip.html").read_text()
    assert "window.duration" in text and "window.seek" in text and "setTimeout" not in text and "transition" not in text


def test_slides_as_a_piece(tmp_path):
    path = launch(tmp_path, "# Cat Naps\n")
    doc = pymupdf.open()
    for text in ("Cat Naps", "Cats sleep 70% of the day"):
        doc.new_page(width=960, height=540).insert_text((72, 90), text, fontsize=30)
    doc.save(tmp_path / "talk.pdf")
    config = json.loads(path.read_text())
    config["pieces"] = {"talk": {"file": "talk.pdf", "expect": ["cats sleep much"]}}
    path.write_text(json.dumps(config))
    code, out = run("check_launch.py", path)
    assert code == 1 and "not in the paper: 70%" in out and "does not name it" not in out and "not taken in" not in out, out


def test_numbers_of_the_paper_and_minutes_of_speech():
    sys.path.insert(0, str(SCRIPTS))
    import make_pages

    numbers = "\\newcommand{\\Sleep}{50\\%}\n\\newcommand{\\Fewer}{$-$3}\n"
    assert make_pages.fill("{{Sleep}} and {{Fewer}}", numbers) == "50% and −3"
    with pytest.raises(SystemExit, match="Wake"):
        make_pages.fill("{{Wake}}", numbers)
    assert make_pages.minutes("word " * 260) == 2 and make_pages.minutes("字" * 230) == 1


def test_small_text_is_found():
    import make_pages

    page = pymupdf.open().new_page(width=960, height=540)
    page.insert_text((50, 50), "large", fontsize=30)
    page.insert_text((50, 90), "tiny", fontsize=9)
    assert make_pages.small(page, 18) == {9: "tiny"}


def test_text_on_text_is_found():
    import make_pages
    page = make_pages.pymupdf.open().new_page()
    page.insert_text((50, 100), "a line of the slide", fontsize=20)
    page.insert_text((50, 124), "the next line, at normal distance", fontsize=20)
    assert make_pages.over(page) == []
    page.insert_text((60, 128), "a footnote", fontsize=14)
    assert len(make_pages.over(page)) == 1


def test_the_example_pages_have_speech_and_headings():
    for name in ("slides.html", "poster.html"):
        parts = (SCRIPTS.parent / "assets" / name).read_text().split("-->", 1)[1].split("<section")[1:]
        assert parts and all("<aside>" in p and ("<h1>" in p or "<h2>" in p) for p in parts)
