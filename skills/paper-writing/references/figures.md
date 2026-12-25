# Figures and tables

A figure earns its place by showing a relation or leaving an impression that
prose cannot (`SKILL.md`, section 5). The first figures alone should convey
the idea.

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
5. **The details**, below. They cannot rescue a figure that failed a step
   above: when one looks wrong, return to step 1 before adjusting any of them.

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

## Tables

- A table does the comparison for the reader: never make them hunt for which
  rows to compare, and repeat a baseline row if that helps.
- One that compares systems on properties uses marks (yes, in part, no), with
  the wording in the caption; cells full of phrases are not read.

## Captions

They stand alone, in a fixed order. First a bold title that says what the
figure or table is (what is plotted or listed, for which systems and data);
then how to read it (panels, axes, markers); last, one sentence with the
conclusion. A caption that opens with the conclusion leaves the reader not
knowing what they are looking at. The caption says what a table is; the prose
beside it says what it shows.

## Details

What makes a figure look good is mostly restraint: few colours, few sizes, few
words, everything aligned, and one thing that stands out.

**Format.**
- Diagrams and plots are vector, always. Draw in SVG, TikZ or a plotting
  library, and include PDF: LaTeX does not take SVG directly, so export it and
  keep the source. Raster only for photographs and screenshots, at 300 dpi or
  more at printed size.
- Embed all fonts; avoid Type 3 fonts (in matplotlib, `pdf.fonttype: 42`).
- `uv run scripts/check_figures.py paper.pdf` reports low-resolution rasters,
  inline rasters to review, and fonts that are not embedded or are Type 3.

**Size and type.**
- Draw at the printed width, one column or the full text width, and include
  without scaling. Text and lines then come out as drawn.
- Text in the figure is 7 to 9 pt at printed size, never larger than the body
  text, in one family, with at most two sizes and one bold.
- Lines have two weights: about 0.5 pt for axes and frames, 1 to 1.5 pt for
  what carries the claim.

**Colour.**
- Start in grey. Give colour only to what the claim is about, and one strong
  colour to the thing the reader should see first.
- Three hues at most beside grey; four or more groups are better split into
  panels or labelled directly. A colour means one thing, and keeps it in every
  figure.
- Choose by the kind of data: separate hues for categories; one hue from light
  to dark for an ordered quantity; two hues meeting in a neutral grey for
  values on either side of a midpoint. Never a rainbow scale.
- It has to work for colour-blind readers and in grey print. Do not let red
  against green carry a difference; back colour up with position, shape, line
  style or a label. The Okabe-Ito set is a safe start: blue `#0072B2`,
  vermilion `#D55E00`, green `#009E73`, orange `#E69F00`.
- In diagrams, fill large areas with a pale tint and use the full colour for
  outlines and marks. Text stays black or dark grey on any fill.
- No gradients, shadows, 3D or decorative backgrounds.

**Diagrams.**
- Align everything to a grid, with equal gaps and equal sizes for things of
  the same kind. Leave white space; do not frame what spacing already groups.
- Arrows have one style and one meaning, run straight, and do not cross.
- Icons come from one set, with one line weight and one size, under a licence
  that allows use. An icon replaces a word or goes.

**Plots.**
- Remove the top and right frame; keep the grid faint or leave it out.
- Label lines and groups directly where there is room, in place of a legend.
- Bars start at zero. Panels that are compared share their axes. Axes name the
  quantity and its unit.
- Error bars or bands appear where the claim rests on a difference, and the
  caption says what they are.

**One visual language.** Font, palette, icon set, line weights and the meaning
of colours are the same in every figure; put them in one style file that every
figure loads.

**Little text inside.** Titles, labels and the single sentence the figure must
say; explanation goes to the caption and the text. Text inside a figure
follows the paper's terms and claims, and changes with them.

**Look at it as the reader will:** on the compiled page at 100%, then in grey,
then from arm's length. What stands out from there should be the claim.
