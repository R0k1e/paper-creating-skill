# paper-writing

An Agent Skill for writing, restructuring and reviewing research papers and
technical reports to top-venue standard. It gives an agent one model of what a
paper is, rules that follow from it, a review procedure, and scripts that
check what can be checked mechanically.

**The model.** A paper is the argument for one idea, told at four resolutions:
one sentence, then title, abstract and Figure 1, then the introduction, then
the body. Each layer tells the whole story and is unfolded from the layer
above it, never assembled from the one below. Every group of items in the
paper (gaps, design parts, findings, related work, figures) is organized by a
model that explains it, not listed in the order it was found.

The skill covers argument, structure, coherence, tone, numbers, citations,
figures and typesetting. It does not search the literature.

## Contents

```
skills/paper-writing/
├── SKILL.md                  the model, rules, review procedure and checklist
└── scripts/
    ├── check_layout.py       short last lines, empty column bottoms, page limit (PDF)
    ├── check_figures.py      low-resolution rasters, unembedded or Type 3 fonts (PDF)
    ├── check_citations.py    references that cannot be found or disagree with their record
    ├── check_claims.py       ledger of citing sentences checked against the cited work
    └── check_layers.py       symbols, equations and numbers where the top layers exclude them
```

## Install

**Claude Code, as a plugin:**

```
/plugin marketplace add R0k1e/paper-writing-skill
/plugin install paper-writing@paper-writing
```

**Any agent tool that reads Agent Skills:** copy or link the skill folder into
its skills directory, for example:

```sh
git clone https://github.com/R0k1e/paper-writing-skill
ln -s "$PWD/paper-writing-skill/skills/paper-writing" ~/.claude/skills/paper-writing   # Claude Code
ln -s "$PWD/paper-writing-skill/skills/paper-writing" ~/.codex/skills/paper-writing    # Codex
```

The scripts run with [uv](https://docs.astral.sh/uv/); the two that read
PDFs declare PyMuPDF inline, so `uv run scripts/check_layout.py paper.pdf`
needs no setup. The others use only the standard library.

## Use

Ask the agent for the work; the skill loads when the task is about a paper.

> Write the story file for this paper, then rewrite the abstract and the
> introduction from it.

> Review the paper in `paper/` (sources and `main.pdf`) against the
> paper-writing skill.

For a review, the skill asks for a fresh agent that has not seen the writing
conversation, with a fixed brief, reading the layers from the top down.

`check_citations.py` sends only titles, DOIs, arXiv identifiers, ISBNs and
URLs from the `.bib` file to Crossref, arXiv, Semantic Scholar, Open Library
and the entries' own URLs.

## Sources

The layered, self-similar structure follows Mensh and Kording, "Ten simple
rules for structuring papers" (2017); the three moves of the introduction
follow Swales' Create a Research Space model (1990); the broad-narrow-broad
sequence is the hourglass model of the research article; the expectations for
sentences follow Gopen and Swan, "The Science of Scientific Writing" (1990);
the rules on contributions, intuition and readers follow Peyton Jones, "How to
write a great research paper"; the requirement that the end answer the
beginning follows Schimel, "Writing Science" (2012).

## License

MIT
