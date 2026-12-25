# From numbers to a finding

A number says what happened in this experiment. A finding says something that
holds in a case that was not tested. This work is done on the data, before any
prose, and is where most of a paper's worth is made.

## Look before counting

Read some twenty raw outputs, right and wrong, before trusting any total. Name
what the wrong ones share. Check on five of them by hand that the score says what
it is meant to say.

## Four levels

Each main claim climbs all four; write the highest one reached in its `insight`
field.

| Level | Answers | Example |
| --- | --- | --- |
| Number | what came out | Reranking raises accuracy from 61% to 70%. |
| Pattern | where it holds and where not | Nearly all of the gain is on questions that need two documents; on one-document questions it is 1 point. |
| Reason | why, and how we know | The second document is usually retrieved but ranked below the cut. Where it is already above the cut, reranking gains nothing. |
| Consequence | what the reader now thinks or does differently | The retriever finds the evidence; the cut loses it. A larger cut buys most of the gain without a reranker. |

## Questions to ask of a result

Ask of each main result:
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
- *What would the reader have guessed?* Write the guess down. Where the result
  differs, say so; that sentence is the insight. Where it does not, the result
  needs one line.
- *What do the cases look like?* Read some twenty of them, right and wrong, and
  name what they share before looking for a statistic of it.

## Earning the reason

An explanation that fits the number it was made for
proves nothing: it was made to fit. Derive one more thing that must be true if
it is right and would not be under the next best explanation, and look; the
data at hand often suffice, by a split or a count, without a new run. If it
holds, state the reason. If it cannot be checked, say "may" once and move on.
If it fails, that too is worth a sentence.

## Results that do not fit

They are the most useful ones. Record them in `runs.md` like the others, say
what they do to the claim (narrow it, leave it open, refute it), and change the
claim. Three that point the same way are a new claim. A run is `void` only for a
fault that would have voided it whatever it had shown.

## Robustness

Before a claim is called supported, take away in turn the one item, group,
system or judge that carries most of it, and see what is left. If the claim now
fails, it is a claim about that item. If it shrinks, record both numbers.
