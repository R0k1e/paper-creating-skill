# Designing an experiment

An experiment is there to settle a claim against its strongest doubt. It is
designed from the two, not from what is easy to run.

## What the paper has to establish

Each of these is argued with evidence. The authors saying so is not evidence.

| The reader doubts | What settles it |
| --- | --- |
| **Is the problem real?** | it is found outside the setting the authors built, with how often and at what cost; and the obvious fix, once tried, does not remove it |
| **Is the claim true?** | a comparison that would have come out differently if it were false |
| **Is that the reason?** | the other explanations are tested and fail, or the proposed one predicts something they do not |
| **How far does it hold?** | the result shown separately for each model, dataset or condition, with where it weakens |
| **What is new here?** | what the reader, or the prior work, would have predicted is stated, and the result departs from it, decides between two views, or puts a size on what was only assumed |

A result everyone would have guessed is worth its space only if its size, its
cause or its limit was unknown; say which. The expectation is one a reader
really holds, with a source where there is one, not one made up to be beaten.

## Designing: claim by claim

Answer these for each claim in `claims.md` before running anything:

| Field in `claims.md` | Holds |
| --- | --- |
| the heading | the claim, one sentence |
| `doubt` | the strongest doubt |
| `test` | the comparison that answers it |
| `holds if` | the result that supports the claim |
| `fails if` | the result that narrows or refutes it |

1. **Make the claim refutable.** Say of whom it holds, compared with what, in
   which direction and under which conditions. If no result could contradict
   it, it is a definition, and is presented as one.
2. **List the rivals.** Ask what else would give the same numbers: chance; a
   confound that changes along with the factor; the wording or the materials;
   the way it is measured; a weak baseline; one unusual item or model.
3. **Find the comparison on which the claim and the strongest rival disagree.**
   Change only the factor the claim names and hold the rest, pairing the same
   items across conditions where possible. An experiment that both would pass
   shows nothing about either.
4. **Fix the reading beforehand**: which result supports the claim, which
   narrows it and which refutes it.
5. **Run the decisive comparison first**, small, before building the full grid.
   Then give it the size the claim needs.
6. **Sketch the display of each main row** with made-up numbers, once as the
   claim would have it and once as its rival would. If the two look alike, the
   comparison does not decide, or the form hides it. Better found before the
   runs than after.
7. **Drop what serves no row**, and either find evidence for a row with none or
   give up its claim.

What the comparison has to be depends on the kind of claim:

| The claim says | It needs |
| --- | --- |
| X happens, or is common | a sample drawn from the population named, and a rate with its denominator |
| A is better than B | the strongest B, tuned as well as A, on the same items and budget |
| X causes Y | an intervention on X alone; a pattern across subjects is only an association |
| Y happens because of M | a prediction of M that its rivals do not make; removing or supplying M changes Y |
| X is present but not used | both measured on the same instances |
| a part of the design matters | the full design against the same design without it, or with a simple substitute |
| it holds in general | variation in what the claim generalizes over, each reported, not only the pool |
| there is no difference | an interval narrow enough to exclude a difference that would matter |

## Setting

Every choice is made for the claim and can be defended in one sentence. A
choice whose only reason is convenience is stated plainly as a setting.

| Choice | Decide | The reader must be able to see |
| --- | --- | --- |
| **Task and data** | what stands for the situation the claim is about, hard enough to separate the conditions | why it represents it, where it comes from, how it was checked |
| **Subjects** | which models, systems or people, and versions | that they cover what the claim generalizes over |
| **Conditions** | the factor varied and its levels, and the baseline | what differs between any two, and that nothing else does |
| **Baselines** | the strongest existing method and the simplest plausible one | that each had the same information, budget and tuning |
| **Measures** | what counts as success and as each kind of failure | that it measures the claim itself, and what it misses |
| **Labels and judges** | who or what decides, and on what rule | agreement with a check independent of the judge |
| **Size** | items, repeats and seeds, one rule for all conditions | that the smallest difference claimed exceeds the noise |
| **Protocol** | order, prompts, stopping, exclusions | that it was the same for all, and enough to repeat it |

- Counts follow one rule. Where one condition has more or fewer runs than
  another, the reason is stated or the counts are made equal.
- Measure the cost along with the gain: an improvement on one measure is
  reported with what it does to the others.
- No tuning per scenario, and none on the data that is reported.
- The setting is realistic where the claim depends on it, and controlled where
  the comparison does. Where the two pull apart, one experiment does each.

## The questions, by kind of paper

- **Method or system:** is it better than the strongest baselines; which design
  causes the gain; how far does it reach, in harder or out-of-distribution
  settings?
- **Analysis:** does the phenomenon exist; what causes it, and what does not;
  under which conditions does it hold, and what follows from the cause?
- **Dataset or benchmark:** can the labels be trusted; does it separate systems
  that should differ; what does it show that earlier ones could not?
