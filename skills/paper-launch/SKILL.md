---
name: paper-launch
description: Take a finished paper public. Use when preparing the code and data of a paper for open source, the signed preprint and its sources for arXiv, the README, project page, icon, cover, short video, talk slides, poster or Hugging Face entry of a paper, when planning the day it goes out, or when asked whether a release is ready. Starts from a finished PDF; writing the paper is paper-writing, presenting its author is personal-brand.
---

# Paper launch

A paper that is finished is not yet found, understood in ten seconds, or used.
This skill makes the public pieces around it, once, from the paper, and checks
them, until all that is left for the author is to choose and to press publish.

| | Paper (`paper-writing`) | Launch (this skill) |
| --- | --- | --- |
| Reader | a reviewer who reads for doubts | a passer-by who gives it ten seconds |
| Holds | the whole argument, with costs and limits | one thing, and something to use |
| Wins by | evidence | being tried and passed on |

**One rule binds the two.** A public piece may say less than the paper, never
more. A number, a comparison or a "first" that is not in the paper does not
appear outside it, and a cost that changes the advice goes along with the advice.

## The way

Each step rests on the one before. Steps 2 to 5 can run side by side; step 8 has its own dates.

1. **Say it.** Fill the head of `launch.json` from the paper: the name, the one
   sentence, one case, one number, what a reader can use tomorrow, what is never
   said. Show the author two or three candidates for the sentence; the choice is
   the author's.
2. **Open the source** (`references/opensource.md`): decide what is released, make
   a clean repository, licences, a README, a trial in a fresh copy.
   `scripts/check_release.py`.
3. **Preprint** (`references/entries.md`): the signed version, sources without
   comments, the abstract as plain text, links to code and page.
4. **Things to see** (`references/showing.md`): icon, cover, a clip of about 15
   seconds. `scripts/make_clip.py`.
5. **Places to land** (`references/entries.md`): repository page, project page,
   Hugging Face entry, and posts if the author wants them.
6. **Check together.** `scripts/check_launch.py launch.json --links` until it
   prints `ready`.
7. **Go out.** Give the author one page: the order, for each step the link to
   open, the text to paste and the file to attach. After it is out, put in the
   identifiers that now exist and run step 6 again.
8. **Tell it in person** (`references/presenting.md`): for an accepted paper, the talk and the poster
   for peers at the venue: question, approach, setup, the figures and tables, limits, answers to
   questions. They are not the clip as stills. `scripts/make_pages.py`, then step 6.

Not every paper needs every piece. The repository and the preprint come first. Of
the rest, take what shows the finding best: a method wants a demo, a phenomenon a
clip of one case, a benchmark its question and one instance.

## Who does what

| The author | The agent |
| --- | --- |
| chooses the sentence, the icon and the cut of the clip; agrees with co-authors and employer; signs in, submits, publishes, posts | everything else, up to a page on which only the button is left |

Do not create accounts, publish, push, submit or post unless the author asks for
that very action. What has once been public counts as public for good.

## Checking

| Question | How |
| --- | --- |
| **May it go out?** | `check_release.py REPO --private words.txt`: keys, addresses, home folders and private words in the files and in the history; licence; dead links in the README; `--tex` for the sources of the preprint. Then a fresh agent reads a copy for what has no fixed form (`references/opensource.md`) |
| **Does it work?** | the same with `--try`: the commands of the README in a fresh copy with an empty home folder. Then a fresh agent uses a copy with nothing but the README |
| **Is it the same everywhere, and no more than the paper?** | `check_launch.py launch.json`: one name, every number in the paper, nothing on the list of what is never said, no gaps left open |
| **Is it understood?** | the same script shows the first screen, the top of the README, moments of the silent clip, the slides and the poster as seen from afar to fresh readers, and compares with what is written down beforehand |
| **Can it be told and read from afar?** | `make_pages.py`: size of the text, what leaves the page, minutes of speech, the titles in a row |
| **Does it open?** | `--links`, as someone who is not signed in |

Repair and run again without asking. None of them can tell whether a picture is
good: show the author the icon and the sheet of the clip early, two or three
versions at a time.

## Words that sound like a person

Text written for the author betrays itself by what it adds: a lesson, a summary,
enthusiasm, points in threes. Changing the words does not cure it.
- Pages and READMEs: say what it is, show it, stop. No voice is needed.
- Posts in the author's name start from the author's own words: ask for a minute
  of speech (why you did it, what surprised you, what you would tell a friend),
  then only cut and reorder. Every sentence can be traced to one that was said;
  one that cannot goes. Do not make speech formal.
- A post is never required. Without one the launch is still whole.
