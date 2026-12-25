# Which figures, and what each one says

A figure earns its place by showing a relation or leaving an impression that
prose cannot (`SKILL.md`, section 5). The first figures alone should convey
the idea.

## What a figure is for

A figure does three things at once that prose cannot: it holds much, it is
understood at sight, and it asks for little reading. Each has its own failure:
- **Much is held**, because it shows the thing itself: its amount, position,
  order, change. A box with a name in it holds only the name.
- **Understood at sight**, because the point is a shape: something grows, piles
  up, breaks off, crosses over, goes missing. A point that is seen only after
  reading the labels is still prose.
- **Little to read**, because the words are few. Text laid out in coloured boxes
  is a table with decoration: dense, and as tiring as the paragraph.

So the first question is not which boxes to draw but **what the subject looks
like and what happens to it**. Draw that: a document as a page with its lines, a
queue as a queue, a search as the paths it tries, memory as what is kept and what
is dropped. Turn the verb of the claim into the picture ("stays", "drops out",
"splits"). Where the real data can be the drawing, let it be: the actual lines,
lengths and positions, scaled down, look convincing because they are true. Only
what has no look of its own is left to a box.

## Building one

Decide in this order, and stop at the first step that fails.

1. **The claim.** Write the one sentence the reader should say after seeing
   it. If two are needed, there are two figures or none.
2. **The need.** Ask what is lost if that sentence simply stands in the text.
   If nothing is, there is no figure; two or three numbers never need one.
3. **The relation.** Name what the eye has to see:

   | Relation | The reader should see | Usual form |
   | --- | --- | --- |
   | Impression | one concrete case they will remember | a real example, cut to the moment that matters |
   | Structure | what the parts are and how they stand to each other | a diagram whose positions carry the meaning |
   | Contrast | two things that should be alike and are not, or the reverse | the two side by side on one scale, the rest held back |
   | Trend | how something changes along an ordered axis | lines or ordered points, with the change labelled |
   | Proportion | how much of a whole | bars that share a length |
   | Trade-off | gaining on one side and losing on the other | two axes, with an arrow for each move |
   | Exact values | a number to look up or compare | a table |

4. **The form.** Make that relation the most visible thing on the page,
   through position first, then length, then colour. Order, grouping and
   emphasis follow the claim, not the order in the data. Plot what the claim
   needs, not every available metric; what does not serve the relation goes to
   a table in the appendix.
5. **The arrangement of the information.** Do it in words, before drawing:
   - *Content.* List what the reader must see to say the sentence, taken from
     real material: which items, whose words, which numbers. A figure of
     abstract boxes, or of one quotation, is usually too thin; aim for enough
     that a reader finds more on a second look, while the point is seen on the
     first.
   - *Picture.* Name the thing that is drawn and what the eye sees happen to it.
     If the answer is "boxes" or "rows of text", look again; a grid of items is
     right only when the claim is which item goes with which case.
   - *Layout.* Say what a row, a column, a shaded region and a mark each stand
     for. Things to be compared are aligned on one line.
   - *Words.* Cut every word the picture already says. What remains are names on
     things and at most a few short quotations.
   - *Reading order.* Say what is seen first, second and third.
   - *Links.* Reuse the items, icons and colours of the earlier figures, so that
     each figure starts from what the last one taught.
   Sketch it as a text table. If the table does not make the point, no drawing
   will.
6. **The details**, in `craft/drawing.md`. They cannot rescue a figure that
   failed a step above: when one looks wrong, return to steps 1 to 5
   before adjusting any of them. Changing fonts and colours on a figure whose
   arrangement is wrong is wasted work.

**The squint test**, before anyone else sees it: blur the figure until no word can
be read (`scripts/build_figures.py --squint`). The main line must survive: from
where to where, what grows, what stands out. If only patches of colour are left,
the figure has no hierarchy or its point is in the words; go back to step 5.

**The test** is a reader who has not seen the paper. Shown the figure without
its caption, they say its point, and it is the sentence of step 1. If it is
not, change the relation or the form, not the caption.

## The set

The figures and tables tell the story to a reader who only turns the pages:
Figure 1, what is wrong or surprising; Figure 2, how this paper sees it; the
results, one claim each, in the order of the chain; the last, what resolves
it. List them in order with the claim and the relation of each. Two that
share a claim are merged, and a link of the chain that depends on seeing
something and has nothing is the first place to add one. Each hands something
to the next: a name, a colour, an order, a case. The appendix continues the
same sequence, in the paper's order.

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
4. **Make the difference the first thing seen.** Put the two on one axis, side
   by side or one above the other, in the same form; mark what differs in one
   strong colour, the same in both; keep everything else quiet. Say who or
   what each side is.
5. **Test it** on a cold reader before any polishing.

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

In two-column venues it is usually a one-column figure at the top of the
right column; in one-column venues, a full-width figure under the title or
the first paragraph.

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

Figures 1 and 2 use the same names and symbols, and when both draw the system
they show the same parts. It stands early in the method and is usually full
width; one column is enough when the structure fits it.

## Results figures

Each zooms into one part or shows one result, and answers one question. Its
axes and groups follow the structure of Figure 2, and it draws the comparison
its sentence names, not all that were run.
