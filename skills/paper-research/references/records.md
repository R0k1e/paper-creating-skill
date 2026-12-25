# The files

Each entry is a heading `## ID: text` and lines `- field: value`. A field may be
repeated. A value may go on in indented lines. Text between entries is free.
`python scripts/check_research.py --new research` writes empty files.

## claims.md

```
## Q1: Do reranking gains come from recall or from the cut?
- who cares: anyone who pays for a reranker on every query
- real case: support search at 40 ms per query, half of it reranking
- expected: rerankers help because they judge relevance better
- stop if: a larger cut does no better than chance
- decided: author, 2026-03-02

## C1: Most of the gain of reranking comes from documents just below the cut
- status: supported
- main: yes
- doubt: a larger cut helps only because it gives the reader more text
- test: larger cut against the same amount of random text, same questions
- holds if: the larger cut gains at least half of what reranking gains
- fails if: random text gains as much
- runs: R1, R2
- evidence: results/cut.csv
- number: 6.1 = python analysis/cut.py --gain
- ruled out: longer input alone; random text of the same length gains 0.4
- insight: the retriever finds the evidence and the cut loses it
```

`status`: `open`, `supported`, `narrowed`, `refuted`, `dropped` (the last three
with `why`). `main: yes` marks what the paper would stand on. `evidence`: small
files that show the result without the raw data (a table, a plot). `number`: a
value, `=`, and the command that prints it, run from the project folder. `ruled
out`: another explanation and what speaks against it.

## runs.md

```
## R1: cut of 5, 10, 20 and 50 documents on 400 questions
- for: C1
- date: 2026-03-05
- setting: reader model-x 1.2, temperature 0, seed 1-3, index of 2026-02-01
- command: python run.py --cut 5 10 20 50
- code: 4f2a91c
- data: runs/cut/
- status: done
- result: accuracy 61, 66, 68, 68
```

`status`: `planned`, `running`, `done`, `failed`, `void` (the last two with
`why`). `setting` holds all that could change the result: versions, prompts,
parameters, what the system could see, how it was scored. `data` is the full
output of every single run, not a summary.

## related.md

```
## W1: Smith et al. 2025, Rerankers at scale
- link: https://arxiv.org/abs/2501.00000
- role: closest
- does: measures the gain of 12 rerankers on 9 collections
- does not: vary the cut, so gain and recall cannot be told apart
- quote: "we rerank the top 100 throughout" (Section 3)
```

`role`: `closest`, `baseline`, `background`. A baseline also has `used`, with the
reason for or against. `does not` is a claim about someone's work: it needs a
quotation or a place to look. The search itself is worth an entry (`## S1:` with
`terms`, `where`, `date`), so that "nobody has done this" says where one looked.

## decisions.md

```
## D1: one paper on the cut, not two
- by: author
- date: 2026-04-01
- why: the second result needs data we cannot release
```

## brief.md

```
## B1: The cut, not the retriever, loses most of the evidence rerankers recover
- decided: author, 2026-04-10
- candidate: Reranking is mostly unnecessary (too strong: fails on W3's data)
- findings: C1, C3
- closest: W1
- difference: we vary the cut and hold the reranker fixed
- weakness: one language; stated in the limitations
- leave out: first pilot with 50 questions, replaced by R1
- never say: internal-index-7
```

`leave out` is for the writer; `never say` is an exact phrase that must not occur
in the paper, which `paper-writing` can check.
