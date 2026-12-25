# Which figures, and what each one says

## What a figure is for

A figure does at once what prose cannot: it holds much, it is understood at
sight, and it asks for little reading. The three fail separately:
- It holds much when it shows the thing itself, its amount, place, order or
  change. A box with a name in it holds only the name.
- It is understood at sight when its point is a shape: something stays, piles
  up, breaks off, crosses over, goes missing.
- It asks for little reading when the words are few. Sentences laid out in
  coloured boxes are a decorated table, as tiring as the paragraph.

## Building one

Each step decides the next. Stop at the first that fails, and when a figure
looks wrong, come back to the first that is wrong; fonts and colours never
rescue it.

1. **The sentence.** Write the one sentence the reader should say after seeing
   it. Two sentences are two figures or none. Underline its verb: what is
   claimed is usually there ("stays", "ignores", "trades", "falls behind").
2. **The need.** If nothing is lost when the sentence simply stands in the text,
   there is no figure. Two or three numbers never need one.
3. **What the eye sees.** Say what is left when no word can be read, and check it
   against the sentence. This is the step most often skipped. A figure can be
   clear, handsome and true and still say something else: a line that climbs
   says "more", not "what entered stays"; pages that grow say "longer", not
   "it knew better". Whatever is seen first is taken for the point, so what
   varies without being the point (length, count, time) is held constant or
   made quiet.

   | The verb of the claim | A picture that says it |
   | --- | --- |
   | stays, accumulates | layers that keep their height from one step to the next |
   | says one thing, does another | the same object twice, one change between them |
   | drops out, is lost | a thing present on one side and an empty place on the other |
   | grows, falls, saturates | a line, labelled at the change |
   | trades one for the other | two axes and an arrow for each move |
   | is most of, is a small part of | parts of one length |
   | depends on both | a grid whose pattern is a shape: a staircase, a diagonal, a block |
   | passes through, becomes | left to right, the same instance at each stage |

4. **The kind** (next section), then **the picture**: what the subject looks like
   and what happens to it. Draw a document as a page, a queue as a queue, a
   search as the paths it tried. Where the real data can be the drawing, let it
   be. Only what has no look of its own is left to a box.
5. **The content.** Real items, words and numbers, enough that a second look
   finds more than the first. Say what each row, column, region, mark and colour
   stands for; things to be compared are aligned. Then cut every word the picture
   already says.
6. **The details**, in `craft/drawing.md`.

**Two tests.** Blur it until no word can be read (`scripts/build_figures.py
--squint`): what is seen is step 3, or go back there. Then show it, without its
caption, to a reader who has not seen the paper: what they say is step 1.

## The kinds

A paper has few kinds of display, and each answers a different question. Choose
by the question; a wrong kind is the commonest reason a figure does not work.

| Kind | Answers | What it must show | Usual fault |
| --- | --- | --- | --- |
| **Case**: one real instance, often Figure 1 | what does this look like? | the moment that matters, in its own words or pixels | a story to read instead of a contrast to see |
| **Structure**: framework, architecture, taxonomy | what are the parts and how do they stand to each other? | position with a meaning; what is new against what is reused | a box for every component, all equal |
| **Process**: pipeline, flow, data construction, timeline | what happens in which order, and what becomes of the thing? | one instance changing from stage to stage | verbs in boxes, with nothing passing through |
| **Algorithm**: pseudocode | what exactly is done? | inputs, outputs, the loop, the one new line marked | repeats the figure or the prose; code instead of steps |
| **Plot**: line, bar, scatter, distribution, heat map | how much, how does it change, how do they relate? | the one comparison of the claim | every metric and baseline at equal strength |
| **Table**: results, ablation, comparison by property | what is the exact value? | rows and columns ordered by the comparison | numbers whose pattern should have been plotted |
| **Gallery**: outputs side by side | is it really better, and where? | same input, crop and scale; the place that differs marked | chosen successes, not said to be chosen |
| **Look inside**: attention, embedding, trajectory, error map | why does it behave so? | the pattern beside a control in which it is absent | a pretty pattern taken for an explanation |
| **Text exhibit**: prompt, transcript, listing, proof sketch | what exactly was said or run? | the wording, with the telling part marked | long, unmarked, in the main text |

- **Structure or process?** A structure holds at every moment, a process has a
  before and an after. One figure that tries both has arrows with two meanings.
- **Process or algorithm?** The figure carries the idea, the algorithm the
  details needed to rebuild it. Branches and loops that matter go to the
  algorithm. If the steps are three in a row, a sentence does.
- **A table with many empty cells is two tables.** The main text keeps the
  rows that every system has; conditions run on one system only get their own
  table, with a caption that says so. Where a plot then shows the pattern,
  the numbers go to the appendix.
- **One table holds all main results:** every system, every condition, every
  group, best in bold, totals last. The plots beside it each take one pattern
  out of it, and the prose stops reciting its cells.
- **Plot or table?** A plot if the claim is a pattern, a table if the reader
  will look a number up or cite it. The same numbers never appear as both in
  the main text.
- **Case, gallery and look inside** show that something happens, not how often.
  Say how the example was chosen, and give the count beside it.
- By what the paper offers: a method needs structure or process, a main table,
  an ablation, often an algorithm; an empirical finding needs a case and plots;
  a dataset or benchmark needs one instance, how it was made, its make-up and
  a main table; a system needs structure, process and cost; a theory paper needs
  one picture of the idea and a plot that checks it.

## The set

The figures and tables tell the story to a reader who only turns the pages:
Figure 1, what is wrong or surprising; Figure 2, how this paper sees it; the
results, one claim each, in the order of the chain; the last, what resolves it.

Plan them together, in one table, before drawing any, and fill it again from the
blurred sheet when they are drawn:

| Figure | The sentence | Seen without words | Kind | Hands on |
| --- | --- | --- | --- | --- |

- The second and third columns must agree in every row.
- No two rows have the same sentence; a link of the argument that has to be seen
  and has no row is the first place to add one.
- Each hands something to the next: a name, a colour, an order, a case.
- The appendix continues the sequence, in the paper's order.

## Where each goes, and how wide

A display stands where its question comes up in the reader's mind, not where the
numbers were produced.

| Place | The reader asks | Usually |
| --- | --- | --- |
| first page | why should I care? | the case or the one telling plot (Figure 1) |
| end of the introduction, start of the method | how does it hang together? | structure or process (Figure 2) |
| method | what exactly happens in this part? | a zoom into the new part; the algorithm |
| setup | what was tested on what? | one small table of data, conditions or make-up; often none |
| main result | does it hold? | the main table, or the plot of the central finding, on the first page of the results |
| after it | why, when, at what cost? | ablation, trend, trade-off: one display per claim, in the order of the claims |
| end of the results | what does it look like, where does it fail? | gallery or look inside |
| related work, conclusion | | none; at most a table comparing properties |
| appendix | can I check or rebuild it? | full tables, per-group results, prompts, more examples |

- A display that answers no question the text has raised by then moves or goes.
- Cut to the appendix first: a table whose pattern a plot already shows, then
  setup tables, then second examples. Never the main result.

**One column or two.** Width follows the content, not the importance. Draw it at
one column first, at the final type size. It takes the full width when the
sentence needs a long left-to-right run (a process of four stages or more), more
than about five columns of numbers, or panels that must be compared in one row.
A full-width figure with air in it, or whose parts would stack as well, belongs
in one column: it costs twice the space, and it can only stand at the top of a
page, often a page away from its text. In a one-column venue the same question is
full width or text wrapped around it.

## Figure 1: the teaser

It leaves the impression of the central idea. It shows the problem and the
idea side by side (before/after, their way/our way), or, when the
contribution is an insight or an analysis, the two sides of its central
finding, so that a reader who stops there knows what the paper claims.

1. **Write the sentence** the reader should remember. It is the one sentence
   of the paper, said of one case.
2. **Choose the case.** It is real and typical of the finding, not the most
   extreme one, and is understood without background. Where the paper quotes,
   the figure quotes word for word.
3. **Cut it to the two things that conflict or differ.** Setup, further
   results and the remedy leave, unless they are one of the two.
4. **Make the difference the first thing seen.** Draw the same thing twice, in
   the same form and place, so that the only change is the one that matters;
   mark it in one strong colour and keep everything else quiet. Say who or what
   each side is.
5. **Test it** on a cold reader before any polishing. From the figure alone they
   say what was being done and for whom, what went wrong or got better, and why
   that matters. The last is the one most often missing: if the harm or gain
   needs background, name it on the thing itself in two or three words.

What Figure 1 can be, by what the paper contributes:

| The contribution | Figure 1 shows |
| --- | --- |
| a new capability | real inputs beside real outputs |
| a cheaper or simpler way | the old mechanism beside the new one, with what disappears |
| a fix for a failure | the failure on a real input, its cause, and the same input fixed |
| a regularity or a reversal | the one plot that shows it, annotated on the curve |
| a phenomenon or a gap | one real case in which it is seen |
| a benchmark or dataset | one instance from start to score, with the scale in a number |
| a better trade-off | score against cost, all others grey, the new point in colour |

In 44 award papers surveyed by others, two-column papers had Figure 1 on page 1
in 21 of 26 cases, with the longest caption of the paper (median 65 words,
against 42 for all figures), and about one figure or table per page.

In two-column venues it usually stands at the top of the right column; in
one-column venues, under the title or the first paragraph.

## Figure 2: the overview

It gives the reader the structure that the rest of the paper hangs on. Which
structure depends on what the paper contributes:

| The paper contributes | Figure 2 draws |
| --- | --- |
| a system or method | the parts and the flow of one step, numbered where the text walks through it |
| an insight or analysis | the model that explains the findings |
| a dataset or benchmark | how an instance is made, what varies, and how it is scored |

1. **Take the map across the groupings** from the story (`SKILL.md`, section
   4). The figure draws that map, not a list of components.
2. **Give position a meaning.** Decide what left to right and top to bottom
   stand for (time, distance, level), and place everything by it.
3. **Fix the names, the order and the colours here.** The text, the later
   figures and the tables keep them.
4. **Run one instance through it**, the case of Figure 1 where it fits, so
   that no box is abstract.

**The test for Figure 2:** a reader who sees only it says how the thing is built and
how it is judged. A figure of the concepts alone fails this for a benchmark:
following a few real items through every step, one row each, shows the
construction and the concepts at once. The full list of items, labels or
statistics is for the appendix.

Figures 1 and 2 use the same names and symbols, and when both draw the system
they show the same parts. A pipeline usually needs the full width; a grid or a
model of a few parts fits one column.

## Results figures

Each answers one question. Its axes and groups follow the structure of
Figure 2, and it draws the comparison its sentence names, not all that were run.
