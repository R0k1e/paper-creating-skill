# Figures and tables

`SKILL.md`, "Medium", decides which links of the chain get a display. This file
turns them into a set, and each into something understood at sight. The three
that are seen before any text, Figure 1, Figure 2 and the main table, have
their own sections further down. Drawing and captions are in
`craft/drawing.md`.

## What a figure is for

A figure does at once what prose cannot: it holds much, it is understood at
sight, and it asks for little reading. The three fail separately:
- It holds much when it shows the thing itself, its amount, place, order or
  change. A box with a name in it holds only the name.
- It is understood at sight when its point is a shape (something stays, piles
  up, breaks off, crosses over, goes missing) in a form the reader already
  knows.
- It asks for little reading when the words are few. Sentences laid out in
  coloured boxes are a decorated table, as tiring as the paragraph.

## Planning the set

Fill one table before drawing any, from the links that were given a display:

| Link | Part of the paper | The sentence | Seen without words | Kind | Hands on |
| --- | --- | --- | --- | --- | --- |

- **By part.** Most papers need these, and few more:

  | Part | Display |
  | --- | --- |
  | introduction, first page | Figure 1: the one case or plot that makes them care |
  | problem definition | the case of Figure 1 taken further; rarely a new figure |
  | method, or how the study is built | Figure 2; then a zoom or an algorithm for the new part only |
  | setup | at most one small table |
  | results, at their start | the main table, or the plot of the central finding |
  | further results | one display per claim, in the form of its comparison |
  | end of the results | what it looks like, or where it fails if such a case arose |
  | discussion, related work | none; at most one that joins the results, or one table of properties |
  | appendix | the full tables, prompts and examples behind these |

- **In order.** The rows of the set follow the chain, and so the paper. Each
  stands where its question comes up in the reader's mind, not where the
  numbers were produced; one that answers a question the text has not raised
  yet moves or goes.
- **One sentence each.** No two rows share one. "The sentence" and "seen
  without words" agree in every row.
- **Different forms for different claims.** Read down the column of kinds: the
  same kind three times running usually means that the form was taken from
  habit and not from the claim.
- **Joined.** Each hands something to the next: a name, a colour, an order, the
  case. Figure 1 gives the case, Figure 2 the names and the order, the results
  keep both.
- **Balanced.** About one display per page, none of the central claims without,
  no page with two large tables.
- **By what the paper offers.** A method needs structure or process, a main
  table and an ablation, often an algorithm; an empirical finding, a case, the
  main table and plots; a dataset or benchmark, how one instance is made and
  scored, its make-up and a main table; a system, structure, process and cost;
  a theory paper, one picture of the idea and a plot that checks it.

When the set is drawn, read it alone, in order. It tells the whole story: what
is wrong or surprising, how this paper sees it, each result, what resolves it.
A gap is a link without a carrier; two that say the same are one. Then fill the
table again from the blurred sheet. When it is too large, the first to go to
the appendix is a table whose pattern a plot already shows, then setup tables,
then second examples; never the main result. The appendix continues the set, in
the same order.

**One column or two.** Width follows the content, not the importance. Draw it
at one column first, at the final type size. It takes the full width when the
sentence needs a long left-to-right run (a process of four stages or more),
more than about five columns of numbers, or panels that must be compared in one
row. A full-width figure with air in it, or whose parts would stack as well,
belongs in one column: it costs twice the space and often stands a page away
from its text. In a one-column venue the same question is full width or text
wrapped around it.

## Building one

Each step decides the next. Stop at the first that fails, and when a figure
looks wrong, come back to the first that is wrong; fonts and colours never
rescue it.

1. **The sentence.** Write the one sentence the reader should say after seeing
   it. Two sentences are two figures or none. Underline its verb: what is
   claimed is usually there ("stays", "ignores", "trades", "falls behind").
2. **The need.** If nothing is lost when the sentence simply stands in the
   text, there is no figure. Two or three numbers never need one.
3. **What the eye sees.** Say what is left when no word can be read, and check
   it against the sentence. This is the step most often skipped. A figure can
   be clear, handsome and true and still say something else: a line that climbs
   says "more", not "what entered stays"; pages that grow say "longer", not "it
   knew better". Whatever is seen first is taken for the point, so what varies
   without being the point (length, count, time) is held constant or made
   quiet.

   | The verb of the claim | A picture that says it |
   | --- | --- |
   | stays, accumulates | what has entered and what is still there, two lines that run together |
   | says one thing, does another | the same object twice, one change between them |
   | drops out, is lost | a thing present on one side and an empty place on the other |
   | grows, falls, saturates | a line, labelled at the change |
   | trades one for the other | two axes and an arrow for each move |
   | is most of, is a small part of | parts of one length |
   | depends on both | a grid whose pattern is a shape: a staircase, a diagonal, a block |
   | passes through, becomes | left to right, the same instance at each stage |

4. **The kind** (next section), in its common form: an unusual one has to be
   learned before it can be read. Then **the picture**: what the subject looks
   like and what happens to it. Draw a document as a page, a queue as a queue,
   a search as the paths it tried. Where the real data can be the drawing, let
   it be. Only what has no look of its own is left to a box.
5. **The content.** Real items, words and numbers, enough that a second look
   finds more than the first. Say what each row, column, region, mark and
   colour stands for; things to be compared are aligned. Then cut every word
   the picture already says.
6. **The details**, in `craft/drawing.md`.

**Two tests.** Blur it until no word can be read (`scripts/build_figures.py
--squint`): what is seen is step 3, or go back there. Then show it, without its
caption, to a reader who has not seen the paper: what they say is step 1.

## The kinds

Each kind answers a different question. Choose by the question; a wrong kind is
the commonest reason a figure does not work.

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
- **Plot or table?** A plot if the claim is a pattern, a table if the reader
  will look a number up or cite it. The main table gives the main comparison
  once; a plot shows a pattern the table cannot, never the same cells again.
- **Case, gallery and look inside** show that something happens, not how often.
  Say how the example was chosen, and give the count beside it.

**Which form for a result.** The comparison decides:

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

- No two results in a row are shown in the same form unless they are the same
  comparison: a row of bar charts is a table that was not made.
- A table with many empty cells is two tables. The conditions that only some
  systems ran get their own, usually in the appendix.

## Figure 1: the teaser

It leaves the impression of the central idea. It shows the problem and the idea
side by side (before/after, their way/our way), or, when the contribution is an
insight or an analysis, the two sides of its central finding, so that a reader
who stops there knows what the paper claims.

1. **Write the sentence** the reader should remember. It is the one sentence of
   the paper, said of one case.
2. **Choose the case.** It is real and typical of the finding, not the most
   extreme one, and is understood without background. Where the paper quotes,
   the figure quotes word for word.
3. **Cut it to the two things that conflict or differ.** Setup, further results
   and the remedy leave, unless they are one of the two.
4. **Make the difference the first thing seen.** Draw the same thing twice, in
   the same form and place, so that the only change is the one that matters;
   mark it in one strong colour and keep everything else quiet. Say who or what
   each side is.
5. **Test it** on a cold reader before any polishing. From the figure alone
   they say what was being done and for whom, what went wrong or got better,
   and why that matters. The last is the one most often missing: if the harm or
   gain needs background, name it on the thing itself in two or three words.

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

1. **Take the map across the groupings** from the story (`SKILL.md`, "One map
   across the groupings"). The figure draws that map, not a list of components.
2. **Give position a meaning.** Decide what left to right and top to bottom
   stand for (time, distance, level), and place everything by it.
3. **Fix the names, the order and the colours here.** The text, the later
   figures and the tables keep them.
4. **Run one instance through it**, the case of Figure 1 where it fits, so that
   no box is abstract.

**The test for Figure 2:** a reader who sees only it says how the thing is
built and how it is judged. A figure of the concepts alone fails this for a
benchmark: following a few real items through every step, one row each, shows
the construction and the concepts at once. The full list of items, labels or
statistics is for the appendix.

Figures 1 and 2 use the same names and symbols, and when both draw the system
they show the same parts. A pipeline usually needs the full width; a grid or a
model of a few parts fits one column.

## The main table

Many people go to it straight from the title: what is compared, against what,
what do the numbers mean, are they good. Only if that looks useful do they open
the abstract. So it answers by itself what a stranger asks of it:

| The stranger asks | The table answers with |
| --- | --- |
| What is compared? | methods as rows, named by what they do, not by a code name; systems or datasets as columns |
| Against what? | the baseline first, called the baseline, and the paper's own rows set apart |
| What does the number mean? | a head that reads as a sentence with the number ("% of answers that are correct"), and one unit for the whole table where possible |
| Is it high or low? | a rate, not a count, so that the scale is known; an arrow for the good direction; what is perfect, or what chance, people or the best earlier system reach |
| What should I see? | few columns, the measure that decides first and the others after it, the best in bold |

Raw counts without a total, two units side by side and every breakdown at once
are what makes a table unreadable. The breakdowns and the counts go to a full
table in the appendix, and the text quotes the numbers in the unit of the
table.

Its caption is the one that may run longer: it says in a sentence what was done
and explains each measure with an example. Its conclusion is checked against
every cell. The test is the title and the table, given to someone who has seen
nothing else.

## For readers who get only the text

An agent often has the words of a figure without its lines, colours and
positions. So what a figure shows is said once in words, with its number, in
the caption or the sentence beside it, and its labels are whole words. A table
keeps its meaning when flattened: full row names, units in the head, the main
result in the caption.
