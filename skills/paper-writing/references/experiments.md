# Experiments: from claim to evidence

An experiment is there to make a doubting reader accept a claim. It is
designed from the claim and the doubt, not from what is easy to run, and
written so that the reader can follow that design.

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

Fill one row per claim, in the story file, before running anything:

| Claim | Strongest doubt | Comparison that answers it | Result that supports it | Result that narrows or refutes it | Where it is reported |
| --- | --- | --- | --- | --- | --- |

1. **Make the claim refutable.** Say of whom it holds, compared with what, in
   which direction and under which conditions. If no result could contradict
   it, it is a definition, and is presented as one.
2. **List the rivals.** Ask what else would give the same numbers: chance; a
   confound that changes along with the factor; the wording or the materials;
   the way it is measured; a weak baseline; one unusual item or model.
3. **Find the comparison on which the claim and the strongest rival
   disagree.** Change only the factor the claim names and hold the rest,
   pairing the same items across conditions where possible. An experiment
   that both would pass shows nothing about either.
4. **Fix the reading beforehand**: which result supports the claim, which
   narrows it and which refutes it.
5. **Run the decisive comparison first**, small, before building the full
   grid. Then give it the size the claim needs.
6. **Drop what serves no row**, and either find evidence for a row with none
   or give up its claim.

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

## Writing it

**The section** opens by saying what each experiment tests in the argument, in
the order of the chain. Each contribution maps to an experiment that validates
it, and each module or key parameter to an ablation.

**The setup** in the body holds what the reader needs to believe the first
result: what was compared, on what, how many, how it was scored and how far
the scoring can be trusted. The rest goes to the appendix.

**Each subsection** has one shape, and its title is its claim:
1. the question, and why the last result raises it;
2. the comparison, and what each answer would mean;
3. the result, in the one to three numbers that carry it;
4. what it means and where it comes from (mechanism, condition, trend);
5. the strongest other explanation, and what rules it out;
6. the answer, which leads to the next question.

One paragraph makes one claim. Never just "better": say where and why. Later
subsections build on earlier conclusions. Setup details, chronology, "we then
ran" and "Table N shows the results" sentences go entirely.

**Numbers.**
- Every percentage says of what, and every comparison gives both sides.
- A difference the argument rests on has its interval or test, computed over
  the unit that was sampled, not over the many measurements within it.
- A pooled number that hides opposite results is not reported alone.
- Numbers that do not carry the claim go to the table.

**Results that do not fit.** They are reported where the reader would look for
them, with what they do to the claim: narrow it, leave it open or refute it.
The claim is then changed everywhere it is stated, from the story file down. A
prediction that failed is not dropped in silence. A case where the method
stops working is shown when one arises naturally and its cause is clear; it
marks the boundary, and no experiment is built only to find one.
