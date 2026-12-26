---
name: paper-research
description: Run a research project from question to settled claims, keeping the material a paper will need. Use when starting or advancing a project (is it worth doing, what to test next, baselines, settings, related work), when recording or analysing experiments, when asked what material is missing, or before writing starts. Ends with a one-page brief; writing the paper is paper-writing.
---

# Paper research

Research finds out what is true; writing makes one reader believe it. They want
opposite things, so they are done under different rules:

| | Research (this skill) | Writing (`paper-writing`) |
| --- | --- | --- |
| What did not work | is kept, with its reason | is left out, unless it carries the argument |
| Claims | several, each ready to fall | one, which everything serves |
| Order | as it happened | as it is best argued |
| Done when | the claims stand against their strongest doubt | a stranger can retell the paper |

Do not write prose for the paper here, and do not tidy the record to look like
the paper.

## The material

Everything is kept in `research/`, in five files with one form: a heading with an
id, then `- field: value` lines. Formats and an example are in
`references/records.md`.

| File | Holds | Without it |
| --- | --- | --- |
| `claims.md` | the question and why it is worth asking; each claim, its doubt, its test, its state | the introduction has no ground, and nobody knows what a run was for |
| `runs.md` | every run, also failed and void: purpose, setting, command, raw data, result | it cannot be repeated or looked at again |
| `related.md` | the closest works: what each does, what it does not, in its own words; which are baselines and why | nobody can say what is new |
| `decisions.md` | what the author decided, when and why | the same question comes back, or the decision is undone |
| `brief.md` | the one page handed to writing | writing starts from an unsettled story |

The agent keeps these files while the work goes on, without being asked: a run is
entered when it starts, not when it has worked. The author is never asked to fill
them in.

## The loop

1. **Question.** Who would act differently if they knew the answer? One real case
   in which it matters? What do people expect, and what would surprise them? What
   result would end the project? The author judges whether it is worth doing; the
   skill sees to it that the four answers are there.
2. **Claim.** Write the sentence you would like to be true, its strongest doubt,
   and which result would support or refute it, before running
   (`references/designing.md`).
3. **Nearest work.** Before building, find the three to five closest works and
   write what each does and does not do, from the work itself. If one of them
   already answers the question, the question changes now.
4. **Smallest decisive test.** Run the comparison on which the claim and its rival
   disagree, small. Scale only what survived.
5. **Look.** Read raw outputs before totals, then ask where the effect lives, why,
   and what was paid for it (`references/analysing.md`).
6. **Update the claim**: supported, narrowed, refuted or dropped, everywhere it is
   stated. Go back to 2.

Once a week, or when the direction shifts, write the story as it stands in five
sentences. The sentence that cannot be written names the next experiment.

## Who decides

| The author | The agent |
| --- | --- |
| whether the question is worth it; which claim the paper is about; what to leave out; spending money or people's time | everything else: design details, baselines that follow from the claim, repeats, records, analyses, repairs |

When the author has to choose, bring two or three candidates, each with its
evidence, its weakest point and a recommendation. Enter the answer in
`decisions.md` with the date. Only what the author said in words is a decision of
the author.

## Checking

What is written down is not yet true. Three checks, by scripts:

| Check | How | Finds |
| --- | --- | --- |
| **Is it there?** `scripts/check_research.py research` | goes through the files | missing fields, claims without a run, runs without data or setting, related work without a quotation. What cannot be made up later is listed first, under NOW |
| **Is it so?** the same with `--numbers` | runs the command behind each number and compares; compares raw data with their fingerprints (`--seal` after a run) | numbers that no longer come out, data that were changed |
| **Does it follow?** `scripts/blind_read.py research` | fresh agents see the question, the test and the results, not the claim, and say what they show and what else could explain it | claims stronger than their evidence, and rival explanations nobody wrote down |

Rerunning shows that a command still prints its number, not that it counts what
the sentence says. That takes three more things:
- **One definition.** What counts as a case, an error or a success is written once
  and called everywhere, also in a quick count made to answer a question.
- **Totals that must agree.** The analysis stops when an error lies outside the
  cases counted, when parts do not add up to the whole, or when two ways to the
  same total differ. Put a known fault back once to see that it stops.
- **A second count.** Before submission, a fresh agent gets the sentences and the
  raw results, not the analysis code, computes every number itself and reports
  what differs in value or in definition.

Repair what they find and run them again; bring the author only what is the
author's to decide. They cannot tell whether an idea is good.

## Handing over

Writing may start when the main claims stand; side questions can stay open.
1. Draft `brief.md`: two or three candidates for the one sentence, the claims that
   carry each, the closest work and the difference, the weaknesses, and what stays
   out of the paper. The author chooses.
2. `scripts/check_research.py research --handoff` must report nothing.
3. The record stays open. A gap found in writing comes back as a claim or a run.

## An existing project

Fill the files backwards from what is there: scripts, logs, result files, the
draft. Copy only what a file shows; what cannot be found is entered as `unknown`
and is a gap, never guessed. Then run the first check.
