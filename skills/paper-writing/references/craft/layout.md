# Layout

A reviewer sees the pages before reading a sentence, and ragged pages read as
an unfinished paper. Open this file when the content is settled.

- **The venue's rules come first.** They differ by venue, year and track, so
  they are looked up on its own site when the venue is chosen, again when it
  changes and before submitting: pages for the main text and what counts
  towards them, the heading after which nothing counts, one or two columns,
  length of the abstract, required sections and checklists, anonymity, file
  format. Download the template of this year into a folder of its own. The
  answers stand once, in `review.json` (`venue`, `main_pages`, `checks`; format
  in `scripts/check_all.py`), and every script reads them from there. Moving to
  another venue means a new template and new answers there, then the space
  divided anew ("Space" below), Figure 1 and full-width floats placed anew, and
  every page looked at.
- **Page budget.** It is used in full, and the main text ends within it. How it
  is divided is settled before writing: see "Space" below.
- **Lines and columns.** No paragraph, caption or abstract ends on a few words,
  no column bottom is empty, no line is overfull. Fix a short line by rewording
  with real content, never filler; fix a gap by moving floats or tightening
  text. In a unit every reader sees, a layout fix never adds words for the sake
  of the line: change a sentence elsewhere, or say something more.
- **Really full.** TeX makes every column end at the same height by stretching
  the space between paragraphs, around headings and around floats, so a column
  can look full while a line or more would still fit. Nobody sees this in the
  PDF line by line, but the page looks airy beside a tight one.
  `scripts/check_tightness.py main.tex --pages N` measures it. Under one line
  no more text fits, and the column is full. At one line or more, look for the
  cause just below it: a heading, a float or a paragraph's first or last line
  that did not fit and moved on whole. Lengthen or shorten a paragraph above by
  the lines reported, or move the float. Repeat from the first page on, since
  each fix moves everything after it, and only once the text is settled.
- **Floats.** Figure 1 is on the first page. Every float is on the page of its
  first mention or the next, beside the text that discusses it: check after any
  edit that changes the length of the pages before it. Width follows the
  content (`thinking/figures.md`): a full-width float can only stand at the top
  of a page.
- **Template.** It is untouched, and footnotes and captions follow its style.
  The test is scope: a setting that applies to every page or to every element
  of a kind (text width, margins, line spacing, font size, spacing around all
  floats or all lists, the style of all footnotes or captions, a redefined
  template command) is a template change, wherever it is written. A setting on
  one element (the spacing of one list, the size of one table, the placement of
  one figure) is not. Venues reject papers for the first kind.
  `scripts/check_template.py main.tex --official FOLDER` compares the style files
  with the venue's and finds such settings; `--loads "[review]{style}"` makes
  sure that the option for an anonymous submission is on.
- **Appendix.** It starts on a new page, and is laid out with the same care:
  readable type (no table below the size of a caption), space between rows,
  each float beside its paragraph. Narrow tables stand in pairs across the
  page; a wide one is placed in the source a section early, since it can only
  appear at the top of a later page, and one that is taller than the template
  allows holds up all that follow. If pages of tables remain, there are too
  many tables (`sections.md`, Appendix).
- **Engine.** Line and page breaks depend on the engine that builds the PDF.
  Check every build of the paper (anonymous and named) on a PDF built the way
  the reader's copy is built, not on another engine's output.
- **Look.** Render every page to an image and look at it after the last change,
  appendix included. Compile warnings and text checks do not show a clipped
  title, a table of ragged two-line rows, a float far from its text or a
  half-empty page. A change to a figure or table is not done until its page has
  been seen.

`scripts/check_layout.py paper.pdf [--end-marker HEADING] [--page-limit N]`
reports short last lines (narrower than a third of the column, or at most three words on less than half
of it) and a paragraph's last line alone at the top of a column, in body
paragraphs, captions and the abstract, empty space at column bottoms on main-text pages,
and whether the main text ends within the limit and how many lines are left.
`scripts/check_tightness.py main.tex [--pages N]` builds a temporary copy of
the paper (tectonic or latexmk) and reports how much each column was stretched.
Body size and one- or two-column layout are detected. Run the scripts with `uv
run scripts/NAME.py ...`; those that read the compiled PDF declare their one
dependency inline. The check scripts print their findings and exit non-zero if
there are any.

## Space

Space tells the reader what matters. Divide the pages before writing, by the
chain: the links that are new or will be doubted get the most, what the reader
already accepts gets the least.

What is usual, from 56 long papers drawn at random from ACL 2025 (published
versions, main text about 8.5 pages; middle half in brackets; figures and
tables count to the section they stand in):

| Part | Pages | Share |
| --- | --- | --- |
| Introduction, with Figure 1 | 1.3 (1.1-1.5) | 15% |
| Related work | 0.7 (0.5-0.9) | 8% |
| Problem, method or data | 2.5 (2.0-3.3) | 29% |
| Experiments and results | 3.4 (2.5-4.0) | 40% |
| Discussion, where there is one | 0.7 (0.4-1.0) | 8% |
| Conclusion | 0.2 (0.2-0.3) | 2% |
| Figures and tables, together | 9 (8-10) | |

`scripts/measure_sections.py` measures a paper, or a set of papers.

These are a check, not a target. A method paper moves space to the method, an
analysis to the results. For another venue, measure a few of its recent papers
of the same kind. A part far outside the range has a reason, or is telling the
reader the wrong thing:
- a setup longer than the results says that the work is the instrument;
- a long introduction usually holds definitions or results that belong below;
- a main claim with less room than a side finding has been misplaced.

**By page.** Each page has one point for someone who only turns the pages,
usually carried by its figure or table.
- Page 1 holds the title, the abstract, Figure 1 and the problem.
- The contribution is on page 2 at the latest, the findings and what to do with
  them by page 3, the main table by the middle of the paper.
- Two pages in a row of text alone, or two large tables side by side, are a
  sign to redistribute.

**Care is not divided like space.** The parts most readers see, and those on
which a reviewer decides, are read word by word, however short; the parts in
which things are looked up need to be correct and easy to search.

| Care | Parts | What it means |
| --- | --- | --- |
| **Every word** | title; abstract; first paragraph; the sentences that state the problem and the contribution; Figure 1; every caption's bold title; the sentence that states each main result; the description of the closest work | each word is weighed: what it claims, what it leaves out, how else it can be read. Cold reads until nobody stumbles |
| **Every sentence** | the rest of the introduction; definitions; what was compared and how it was scored; the argument around each main result; limitations; conclusion | each sentence is needed, follows from the last and is no stronger than its evidence |
| **Every fact** | the rest of the setup; side findings; the body of related work; appendix | numbers, names, prompts and citations are right and complete; plain wording is enough |

The first and last sentence of a paragraph, and the first of a section, move up
one row: a reader who skims reads these.

**What can shrink.** Setup detail that no doubt depends on (versions, settings,
full lists); side findings, to a sentence and an appendix; a number the table
already shows; works in related work that serve neither end of their paragraph;
a discussion that repeats the results. **What cannot:** the problem and why it
is open; the definition a result rests on; how far the measure can be trusted;
the comparison that decides a main claim; a cost or an exception that changes
it.

**When it is too long**, cut in this order: what serves no link; what is said
twice; detail that belongs in the appendix; side findings. The evidence for the
main claims goes last, and the template is never squeezed.
