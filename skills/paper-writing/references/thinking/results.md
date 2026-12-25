# Results: writing up the evidence

How evidence is presented and what is said about it. Designing experiments and
finding out what the data say belong to the research, before writing; where
this file asks for something the material does not hold, that is a gap to be
closed there and not by wording.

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

## The evidence table

One row per claim, in the story file, taken from the material and not from the
draft:

| Claim | Strongest doubt | Comparison that answers it | What it showed | Shown as | Where it is reported |
| --- | --- | --- | --- | --- | --- |

A claim with an empty cell is given up or sent back. A comparison that serves
no row is left out. What the reader must be able to see of the setting: why the
data stand for the situation the claim is about; which systems and versions;
what differs between any two conditions, and that nothing else does; that each
baseline had the same information, budget and tuning; what the measure misses;
how far the judge agrees with a check independent of it; that the smallest
difference claimed exceeds the noise; and the reason for any unequal count.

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
result: what was compared, on what, how many, how it was scored and how far the
scoring can be trusted. The rest goes to the appendix.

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

**Displays.** The main table or plot comes first and each further one takes one
pattern out of it. The form follows the comparison: `figures.md`, "Which form
for a result" and "The main table". Once a display holds the numbers, the prose
keeps the one to three that carry the claim.

**Numbers.**
- Every percentage says of what, and every comparison gives both sides.
- A difference the argument rests on has its interval or test, computed over
  the unit that was sampled, not over the many measurements within it.
- A pooled number that hides opposite results is not reported alone.
- Numbers that do not carry the claim go to the table.

**Results that do not fit.** They are reported where the reader would look for
them, with what they do to the claim: narrow it, leave it open or refute it.
The claim is then changed everywhere it is stated, from the story file down. A
prediction that failed is not dropped in silence. A case where the method stops
working is shown when one arises naturally and its cause is clear; it marks the
boundary, and no experiment is built only to find one.

## From a number to an insight

A number says what happened in this experiment. An insight says something the
reader can take to a case that was not tested. Reading the table aloud ("A
reaches 71.2, B 68.4 and C 65.0") gives the reader nothing the table did not.

**The test.** Cover the numbers in a results paragraph. If what remains still
tells the reader something about the world, it is analysis; if nothing remains,
it is a caption.

**Four levels.** Each main result climbs all four; a side result may stop at
the second.

| Level | Answers | Example |
| --- | --- | --- |
| Number | what came out | Reranking raises accuracy from 61% to 70%. |
| Pattern | where it holds and where not | Nearly all of the gain is on questions that need two documents; on one-document questions it is 1 point. |
| Reason | why, and how we know | The second document is usually retrieved but ranked below the cut. Where it is already above the cut, reranking gains nothing. |
| Consequence | what the reader now thinks or does differently | The retriever finds the evidence; the cut loses it. A larger cut buys most of the gain without a reranker. |

**Where a level is missing.** The pattern, the reason and the exception are
found in the data, not in the prose. If the material has only the number, go
back to it before writing: split the result, read the cases, test the reason.
An untested reason is written once with "may".

**Writing it down.**
- Open with the finding, not the setup or the table: "Reranking helps only
  where the evidence is spread over documents", then the number as its support.
- Put numbers in pairs that make the point. More than three in a sentence, or a
  sentence per row of the table, means that the table is being read aloud.
- Follow a number with what it means, and never with a second statement of the
  number ("a substantial improvement").
- End on what the reader now knows. It is also what raises the next question.
- One insight per subsection. A list of six observations of equal weight is a
  sign that the main one has not been found.

An insight stays within its evidence: it names the condition under which it was
seen, and it does not grow on the way to the abstract.
