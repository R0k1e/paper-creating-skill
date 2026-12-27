# paper-creating

Three Agent Skills that take a paper from question to readers.

| Skill | Use it | Ends when |
| --- | --- | --- |
| **paper-research** | from the first idea on: is it worth asking, what to test, which baselines, what did the data say | the claims stand against their strongest doubt, and the author has agreed to a one-page brief |
| **paper-writing** | from the brief on: story, figures, text, review | strangers who read each part can retell it, and no finding is open |
| **paper-launch** | from the finished PDF on: code and data for others, preprint, README, project page, icon, clip, talk, poster | a stranger can run it, every piece agrees with the paper, and the author has said go |

Research and writing are apart because they want opposite things. Research keeps everything that was
tried and several claims at once; a paper keeps one story and drops its history.
One page connects them, `research/brief.md`, and a gap found in writing goes back.
Each skill also works alone.

They work the same way: what has to be there is written down beforehand, fresh
agents that do not know the answer look at the result, and a script compares and
decides. The agent repairs what is found and runs it again; the author is asked
only about the idea, the claims and the money.

## paper-research

```
skills/paper-research/
├── SKILL.md              the material, the loop, who decides, the checks, handing over
├── references/
│   ├── designing.md      from a claim and its doubt to the comparison and the setting
│   ├── analysing.md      from numbers to a finding; results that do not fit
│   └── records.md        the five files, with an example of each
└── scripts/
    ├── check_research.py what is missing; do the numbers still come out; may writing start
    ├── blind_read.py     fresh agents see the evidence but not the claim, and say what it shows
    └── records.py        reads the files (used by the other two)
```

`check_research.py --numbers` runs the commands written in `claims.md`, so use it
on your own record. `blind_read.py` sends the evidence files of a claim to the
model that reads them.

## paper-writing

**The model.** A paper is worked out in five steps, each settled before the
next: the reader, the one idea, the story, the medium (what carries each link:
prose, a figure or a table) and the expression. The story meets its reader at five stops: found by title and abstract; a first
glance at Figures 1 and 2 and the main table; the abstract and introduction; the body; the
appendix. Each stop earns the next, for a person who jumps between pictures and for an
agent that reads text from the front. Work goes down
the steps, and a fault found in the prose is first looked for in the steps
above it.

The skill covers argument, structure, presenting results, titles, coherence,
tone, numbers, citations, figures and typesetting.

```
skills/paper-writing/
├── SKILL.md                  the model, the five steps, the five stops, how to work
├── references/               read when needed
│   ├── thinking/             what to say, and why a reader would care
│   │   ├── telling.md        the hook and the name, being retold, found by words, read by agents
│   │   ├── results.md        the evidence table, writing up a result, from number to insight
│   │   └── figures.md        planning the set, building one, the kinds; Figure 1, Figure 2, the main table
│   ├── craft/                how it looks and sounds
│   │   ├── sections.md       every part, in the order readers reach it, title to appendix
│   │   ├── sentences.md      paragraphs, sentences, terms, tone
│   │   ├── evidence.md       strength of claims, numbers, references
│   │   ├── drawing.md        size, colour, diagrams, plots, algorithms, tables, captions
│   │   └── layout.md         pages, space and care per part, floats, template
│   └── review.md             cold reads, review against the skill, checks
├── assets/figures/           one style for diagrams and plots, three worked examples
└── scripts/
    ├── icons.py              find open-source icons, save them as vectors with their licence
    ├── build_figures.py      build a set of figures, check it, show it on one sheet
    ├── check_layout.py       short last lines, empty column bottoms, page limit (PDF)
    ├── check_tightness.py    columns that look full but were stretched (LaTeX source)
    ├── check_template.py     the venue's template as published, nothing squeezed (LaTeX source)
    ├── check_figures.py      low-resolution rasters, unembedded or Type 3 fonts (PDF)
    ├── check_citations.py    references that cannot be found or disagree with their record
    ├── check_traces.py       sentences that tell how the work came about instead of what it is (PDF)
    ├── check_claims.py       what every sentence rests on; runs the commands behind the numbers; lists what changed
    ├── check_needed.py       sentences that fresh readers would strike, in every section and the appendix
    ├── check_all.py          runs every check; prints "finished" or what is left
    ├── cold_read.py          fresh readers on the title, first glance, first pages ...; compares with points set beforehand
    ├── check_flow.py         abstract and introduction as wholes: every sentence serves the chain, and the new version reads better than the last
    ├── check_layers.py       symbols, equations and numbers where the abstract and introduction exclude them
    └── measure_sections.py   pages taken by each part, for one paper or a set (PDF)
```

Page limit, template and rules are looked up for the venue at hand and stand once in
`review.json`; nothing in the skill is tied to one venue.

## paper-launch

```
skills/paper-launch/
├── SKILL.md              the eight steps, who does what, the checks
├── references/
│   ├── opensource.md     what to release, licences, a repository that works for a stranger; two fresh agents read it for leaks and try it
│   ├── entries.md        arXiv, Hugging Face, project page, something to try, posts, the day
│   ├── showing.md        icon, cover, clip
│   └── presenting.md     talk and poster for peers at the venue: parts, time, figures, questions, sizes
├── assets/               examples to start from: clip.html, slides.html, poster.html
└── scripts/
    ├── check_release.py  secrets and private words (also in the history), missing files, a fresh copy that runs, a copy for the two agents
    ├── check_launch.py   every piece agrees with the paper and is understood by fresh readers
    ├── make_clip.py      page to mp4, cover and a sheet of still moments
    └── make_pages.py     page to slides or poster as PDF; sizes, overflow, minutes of speech, numbers from the paper
```

It publishes nothing by itself. `check_launch.py` sends the README, the page and stills
of the clip to the model that reads them; `make_clip.py` needs Chrome and ffmpeg, `make_pages.py` Chrome.

## Install

**Claude Code, as a plugin:**

```
/plugin marketplace add R0k1e/paper-creating-skill
/plugin install paper-creating@paper-creating
```

**Any agent tool that reads Agent Skills:** copy or link the three skill folders into
its skills directory, for example:

```sh
git clone https://github.com/R0k1e/paper-creating-skill
for s in paper-research paper-writing paper-launch; do
  ln -s "$PWD/paper-creating-skill/skills/$s" ~/.claude/skills/$s   # Claude Code; ~/.codex/skills for Codex
done
```

The scripts run with [uv](https://docs.astral.sh/uv/); those that
read or draw PDFs declare PyMuPDF inline, so `uv run scripts/check_layout.py paper.pdf`
needs no setup. The others use only the standard library.

## Use

Ask the agent for the work; the skill loads when the task is about a paper.

> Set up the research record for this project and tell me what is missing.

> Write the story file for this paper, then rewrite the abstract and the
> introduction from it.

> Review the paper in `paper/` (sources and `main.pdf`) against the
> paper-writing skill.

`scripts/check_all.py review.json` says whether a paper is finished. A review has two passes. Fresh agents that know nothing of the paper each read
one piece and say what they understood; then a fresh agent reviews the whole
paper against the skill, stop by stop.

`cold_read.py` hands pieces of the paper, and the PDF itself, to fresh agents;
`check_flow.py` hands them the abstract and introduction with the chain of each;
`check_needed.py` hands them the source of every section. All three start them
with the command set in `review.json` (Claude Code by default), which sends them
the pieces of the paper. `icons.py` sends only search words
and icon names to Iconify. `check_citations.py` sends only titles, DOIs, arXiv
identifiers, ISBNs and URLs from the `.bib` file to Crossref, arXiv, Semantic
Scholar, DBLP, OpenReview, Open Library, doi.org and the entries' own URLs.
`check_tightness.py` needs tectonic or latexmk, and builds a temporary copy of
the paper.

## Sources

The layered, self-similar structure follows Mensh and Kording, "Ten simple
rules for structuring papers" (2017); the three moves of the introduction
follow Swales' Create a Research Space model (1990); the broad-narrow-broad
sequence is the hourglass model of the research article; the expectations for
sentences follow Gopen and Swan, "The Science of Scientific Writing" (1990);
the rules on contributions, intuition and readers follow Peyton Jones, "How to
write a great research paper"; the requirement that the end answer the
beginning follows Schimel, "Writing Science" (2012). The counts for award papers
come from [Best-Paper-Writing-Skill](https://github.com/gulucaptain/Best-Paper-Writing-Skill)
(CC BY 4.0).

## License

MIT
