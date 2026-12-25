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

| Claim | Strongest doubt | Comparison that answers it | Result that supports it | Result that narrows or refutes it | Shown as | Where it is reported |
| --- | --- | --- | --- | --- | --- | --- |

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
6. **Sketch the display of each main row** with made-up numbers, once as the
   claim would have it and once as its rival would. If the two look alike, the
   comparison does not decide, or the form hides it. Better found before the
   runs than after.
7. **Drop what serves no row**, and either find evidence for a row with none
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
4. what it means and where it comes from (mechanism, condition, trend): see
   "From a number to an insight";
5. the strongest other explanation, and what rules it out;
6. the answer, which leads to the next question.

One paragraph makes one claim. Never just "better": say where and why. Later
subsections build on earlier conclusions. Setup details, chronology, "we then
ran" and "Table N shows the results" sentences go entirely.

**Displays.** The comparison decides the form:

| The comparison is | Show it as |
| --- | --- |
| the methods against the baselines, the numbers others will cite | the main table |
| one quantity along time, size, distance or difficulty | a line |
| two quantities that should agree and do not | two lines or paired marks, with the gap between them as the subject |
| what each of several actions makes of the same state | one line that splits, or the same cases before and after |
| kinds of case by condition | a heat map or a grid |
| two costs traded against each other | a scatter, one labelled point per system |
| how values spread, not only their mean | the distribution, or the points themselves |
| a few amounts, once | bars, or a sentence |

- The main table comes first. It is often read straight after the title, so it
  answers by itself what a stranger asks of it:

  | The stranger asks | The table answers with |
  | --- | --- |
  | What is compared? | methods as rows, named by what they do, not by a code name; systems or datasets as columns |
  | Against what? | the baseline first, called the baseline, and the paper's own rows set apart |
  | What does the number mean? | a head that reads as a sentence with the number ("% of answers that are correct"), and one unit for the whole table where possible |
  | Is it high or low? | a rate, not a count, so that the scale is known; an arrow for the good direction; what is perfect, or what chance, people or the best earlier system reach |
  | What should I see? | few columns, the measure that decides first and the others after it, the best in bold |

  Raw counts without a total, two units side by side and every breakdown at once
  are what makes a table unreadable. The breakdowns and the counts go to a full
  table in the appendix, and the text quotes the numbers in the unit of the table.
- Each plot after it takes one pattern out of it, and no two results in a row are
  shown in the same form unless they are the same comparison: a row of bar
  charts is a table that was not made.
- A table with many empty cells is two tables. The conditions that only some
  systems ran get their own, usually in the appendix.
- Once a display holds the numbers, the prose keeps the one to three that carry
  the claim.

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

## From a number to an insight

A number says what happened in this experiment. An insight says something the
reader can take to a case that was not tested. Reading the table aloud ("A
reaches 71.2, B 68.4 and C 65.0") gives the reader nothing the table did not.

**The test.** Cover the numbers in a results paragraph. If what remains still
tells the reader something about the world, it is analysis; if nothing
remains, it is a caption.

**Four levels.** Each main result climbs all four; a side result may stop at
the second.

| Level | Answers | Example |
| --- | --- | --- |
| Number | what came out | Reranking raises accuracy from 61% to 70%. |
| Pattern | where it holds and where not | Nearly all of the gain is on questions that need two documents; on one-document questions it is 1 point. |
| Reason | why, and how we know | The second document is usually retrieved but ranked below the cut. Where it is already above the cut, reranking gains nothing. |
| Consequence | what the reader now thinks or does differently | The retriever finds the evidence; the cut loses it. A larger cut buys most of the gain without a reranker. |

**Finding it.** This is done on the data, before writing. Ask of each main
result:
- *Where does it live?* Split it by type of input, by difficulty, by step of
  the process, by system. An average gain that comes from one group is a
  finding about that group.
- *When does it arise?* Follow one case through the process to the step at
  which the right and the wrong ones part.
- *What was paid for it?* Look for what got worse in exchange.
- *What moves together, and what should but does not?* Two quantities that
  everyone expects to agree and that do not are often the best finding of a
  paper.
- *What is the exception?* The one system, dataset or setting that breaks the
  pattern usually points at the reason.
- *What would the reader have guessed?* Write the guess down. Where the
  result differs, say so; that sentence is the insight. Where it does not,
  the result needs one line.
- *What do the cases look like?* Read some twenty of them, right and wrong,
  and name what they share before looking for a statistic of it.

**Earning the reason.** An explanation that fits the number it was made for
proves nothing: it was made to fit. Derive one more thing that must be true if
it is right and would not be under the next best explanation, and look; the
data at hand often suffice, by a split or a count, without a new run. If it
holds, state the reason. If it cannot be checked, say "may" once and move on.
If it fails, that too is worth a sentence.

**Writing it down.**
- Open with the finding, not the setup or the table: "Reranking helps only
  where the evidence is spread over documents", then the number as its
  support.
- Put numbers in pairs that make the point. More than three in a sentence, or
  a sentence per row of the table, means that the table is being read aloud.
- Follow a number with what it means, and never with a second statement of
  the number ("a substantial improvement").
- End on what the reader now knows. It is also what raises the next
  question.
- One insight per subsection. A list of six observations of equal weight is a
  sign that the main one has not been found.

An insight stays within its evidence: it names the condition under which it
was seen, and it does not grow on the way to the abstract.
