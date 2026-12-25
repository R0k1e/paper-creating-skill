# Drawing: size, colour, diagrams, plots, algorithms, tables, captions

Open this when `thinking/figures.md` has settled what the figure says.

What makes a figure look good is mostly restraint: few colours, few sizes, few
words, everything aligned, and one thing that stands out.

**Format.**
- Diagrams and plots are vector, always, included as PDF, with the source kept.
  Diagrams are drawn in HTML/CSS with inline SVG, which aligns, wraps and spaces
  by itself, and printed to PDF; plots in a plotting library. TikZ suits a
  diagram made mostly of formulas; slides or Figma, one the author draws by hand. Raster only for photographs and screenshots, at 300 dpi or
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
- Start in grey. Where one system or condition is the subject, it has the
  strong colour and is drawn last, on top; the others stay pale. Where all are
  equals, no colour is louder than the rest. Give colour only to what the claim is about, and one strong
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
- For every colour, be able to say what it means; one with no answer goes.
- In diagrams, fill large areas with a pale tint and use the full colour for
  outlines and marks. Text stays black or dark grey on any fill.
- No gradients, shadows, 3D or decorative backgrounds.

**Diagrams.**
- Align everything to a grid, with equal gaps and equal sizes for things of
  the same kind. Leave white space; do not frame what spacing already groups.
- What is new is in colour, what is reused in grey.
- Whatever can be drawn as itself is not a box. Draw the operation of an equation
  (selects, merges, drops), not only its name; typeset formulas, and show no raw
  code or variable names.
- Boxes carry the names and symbols of the text and nothing the text does not
  define.
- Arrows have one style and one meaning, run straight, and do not cross.
- Icons come from a mature open set, never drawn by hand or by a model, and all
  from one set (see "Building the set"). An icon stands for one thing in all
  figures and helps the reader recognise it, or goes.

**Plots.**
- Remove the top and right frame; keep the grid faint or leave it out.
- Label lines and groups directly where there is room, in place of a legend.
- Use the form readers already know: bars for amounts, lines for change over
  time, a scatter for a relation. An unusual form (arrows in a plane of two
  errors, layers by origin) has to be learned before it can be read; keep it
  only where no common form shows the claim, and then in the appendix if a
  common one carries the main point.
- Several bar charts in a row say little: each bar is one number. Give each
  figure the form of its claim: a line for a trend or a gap that opens, a line
  that splits for alternatives from one state, a heat map for kind by
  condition. Numbers of one structure (system by condition by group) go into
  one table, not into several bar charts.
- Order the bars or rows by the claim: by size, or baselines first and the
  subject last, the same in every figure.
- Examples shown side by side have the same input, crop and scale; mark the
  spot that differs.
- Bars start at zero. Panels that are compared share their axes. Axes name the
  quantity and its unit.
- Error bars or bands appear where the claim rests on a difference, and the
  caption says what they are.

**One visual language.** Font, palette, icon set, line weights and the meaning
of colours are the same in every figure, from one style file that every figure
loads.

**Little text inside.** Titles, labels and the single sentence the figure must
say; explanation goes to the caption and the text. Text inside a figure
follows the paper's terms and claims, and changes with them.

**Taste.** Rules prevent faults; they do not make a figure good. A first
output looks like the tool that made it, and is never the final one.
1. **Start from a reference.** Pick two or three published figures of the same
   kind that the author likes, and say what exactly is good in each: spacing,
   typeface, palette, line weight, amount of text. Take these, not the drawing.
   Ask the author for them once and keep them beside the paper.
2. **Draw two or three versions that really differ** in form or style, not in
   shade, at printed size, from the same data.
3. **Choose side by side.** Taste is reliable in comparison and vague in
   description: ask "which one, and what bothers you in it", not "is it good".
   The author's choice settles the style for the whole set.
4. **Look, name, fix, look again.** Render it, name the ugliest thing in it,
   fix that one, and render again, until nothing stands out but the claim. Most
   often it is: things almost aligned; text touching text or a frame; too many
   sizes, frames or colours; uneven gaps; default colours and fonts.
5. **Look at the whole set on one sheet.** Two typefaces, two drawing styles, or
   one colour with two meanings are seen only there.

**Building the set.** Once the table of the set (`thinking/figures.md`) is
settled:
1. Copy `assets/figures/` to `figs/src/` of the paper. `style.css` holds the
   typeface, sizes, widths, marks and colours, named by what they mean; set them
   for this paper first. `style.py` gives plots the same ones.
2. Choose icons by eye, one per concept of the story file:
   `uv run scripts/icons.py search robot "open book" --sheet icons.png`
   shows candidates side by side. Fluent Emoji Flat, Noto and Twemoji are
   coloured; Tabler and Lucide are line icons, for a sober look.
   `uv run scripts/icons.py get fluent-emoji-flat:robot --as agent` saves it as
   a vector file named after the concept and records source and licence;
   `--color` and `--swap` recolour it.
3. Draw. `contrast.html` (the same page twice), `grid.html` and `flow.html` show
   the style and the technique. Take the picture the sentence needs, even if
   none of them has it: a filled-in example says what the example said, and
   papers that share one all look alike.
4. `uv run scripts/build_figures.py figs/src --sheet set.png --squint blur.png`
   builds all, checks text size, cut-off text, typefaces and rasters, and draws
   the whole set at printed scale, sharp and blurred. Look at both after each
   change.

Text stays text and shapes stay vector throughout: no blur, shadow or filter,
which print as rasters. Do not trace or redraw a generated image.

**Look at it as the reader will:** on the compiled page at 100%, then in grey,
then from arm's length. What stands out from there should be the claim.

## Algorithms

- Fifteen lines or so, in the notation of the text, with inputs and outputs
  stated. Steps in words and symbols, not in the syntax of a language.
- Mark the lines that are new, and refer to them by number from the text.
- Set it with the venue's algorithm package, as a float with a caption.

## Galleries, internals and text exhibits

- Same input, crop and scale in every column; the method in the same place in
  every row. A small frame or zoom marks where to look.
- Attention and embedding plots carry their control beside them, and one colour
  scale with its bar.
- A prompt or transcript is cut to what is discussed, with the cuts shown and the
  telling words marked; the whole goes to the appendix.

## Tables

- Numbers are aligned at the decimal point, with as many digits as the
  uncertainty supports; units and direction (higher or lower is better) stand in
  the head.
- Rules at top, head and bottom only; space separates groups. Bold marks the best
  in a comparison, by one rule stated in the caption, and ties are all bold.
- A table does the comparison for the reader: never make them hunt for which
  rows to compare, and repeat a baseline row if that helps.
- One that compares systems on properties uses marks (yes, in part, no), with
  the wording in the caption; cells full of phrases are not read.

## Captions

Many readers look only at the figures. So a figure with its caption has to be
understood without the text, and the caption still has to be short, or it is
not read either. Both hold only if the figure does most of the work:
- **In the figure:** labels on the things themselves, a heading for each part,
  a key to marks and colours, units, names written out. A real case shows its
  own content.
- **In the caption:** what cannot be drawn. If it has to explain an abbreviation
  or which panel is which, change the figure first.
- **In the text:** setup, reasons, exceptions, further findings.

The caption keeps a fixed order:

| Part | Says | Example |
| --- | --- | --- |
| 1. **Bold title** | what is shown, of what: a noun phrase, not a sentence | **Errors left by three requests, by agent.** |
| 2. How to read it | panels, axes, marks, colours, units, what a good value is | Each arrow starts at the plain request and ends at another. Down and left is better. |
| 3. What it is based on | how many, what the interval is, only if needed to read it | 96 documents per point. |
| 4. The conclusion | one sentence, the claim of the figure | Asking for both checks lowers one error without raising the other in two of three agents. |

- A caption that opens with the conclusion leaves the reader not knowing what
  they are looking at. Some venues and authors prefer it that way round; then do
  it in every caption. Mixing the two is the fault.
- Between them, figure and caption explain every mark, abbreviation and colour,
  in the words of the text.
- The test: someone who sees only this figure and its caption says what was
  compared, how to read it and what came out.
- What the figure already shows is not described ("the blue bar is higher").
  Setup, reasons and further findings go to the text.
- Three sentences or so, about 25 to 45 words. Parts 2 and 3 are left out where
  the figure shows them. All captions have the same form and end mark.
- The text beside it interprets; it does not repeat the caption.
- Write it with the figure: when part 4 is hard to write, the figure has no
  claim.
