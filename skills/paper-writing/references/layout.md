# Layout

A reviewer sees the pages before reading a sentence, and ragged pages read as
an unfinished paper. Open this file when the content is settled.

- **Page budget.** It is used in full, and the main text ends within it. How it
  is divided is settled before writing: see "Space" in `parts.md`.
- **Lines and columns.** No paragraph, caption or abstract ends on a few
  words, no column bottom is empty, no line is overfull. Fix a short line by
  rewording with real content, never filler; fix a gap by moving floats or
  tightening text. In a unit every reader sees, a layout fix never adds words
  for the sake of the line: change a sentence elsewhere, or say something
  more.
- **Floats.** Figure 1 is on the first page. Every float is on the page of its
  first mention or the next, beside the text that discusses it: check after
  any edit that changes the length of the pages before it.
- **Template.** It is untouched, and footnotes and captions follow its style.
  The test is scope: a setting that applies to every page or to every element
  of a kind (text width, margins, line spacing, font size, spacing around all
  floats or all lists, the style of all footnotes or captions, a redefined
  template command) is a template change, wherever it is written. A setting on
  one element (the spacing of one list, the size of one table, the placement
  of one figure) is not. Venues reject papers for the first kind.
- **Appendix.** It starts on a new page.
- **Engine.** Line and page breaks depend on the engine that builds the PDF.
  Check every build of the paper (anonymous and named) on a PDF built the way
  the reader's copy is built, not on another engine's output.
- **Look.** Render every page to an image and look at it after the last
  change, appendix included. Compile warnings and text checks do not show a
  clipped title, a table of ragged two-line rows, a float far from its text or
  a half-empty page. A change to a figure or table is not done until its page
  has been seen.

`scripts/check_layout.py paper.pdf [--end-marker HEADING] [--page-limit N]`
reports short last lines (narrower than half the column) in body paragraphs,
captions and the abstract, empty space at column bottoms on main-text pages,
and whether the main text ends within the limit. Body size and one- or
two-column layout are detected. Run the scripts with
`uv run scripts/NAME.py ...`; those that read the compiled PDF declare their one
dependency inline. The check scripts print their findings and exit non-zero if
there are any.
