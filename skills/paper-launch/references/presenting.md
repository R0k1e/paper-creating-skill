# Talk and poster at the venue

They are for an accepted paper and for peers: people of the field who chose to come, know the
terms, doubt, and will ask how it was done. They want the question, how the answer was
found, the evidence, and what they can use. A clip or a project page (`showing.md`) stops a passer-by with one
surprise; its stills put on slides are not a talk. (A deck about a person's own work, for an
interview, is `personal-brand`.)

Start from the final paper: its figures, its main table, its names and colours. First look up what the venue gives:
minutes for speaking and for questions, format, the size and orientation of the poster, a template, a deadline for upload.

## What both must hold

| Part | A peer asks |
| --- | --- |
| problem, on one real instance | what goes wrong, and who meets it? |
| question or gap | what was not known, and why could earlier work not tell? |
| approach | what did you do that lets you answer it? |
| setup | on what, how many, against which baselines, measured how, and is the measure sound? |
| three or four results | what is the evidence? (a figure or a table each) |
| meaning | why is it so, and what should I do differently? |
| limits | where does it not hold? |

What is left out is the second level: all settings, extra tables, proofs, most citations. It is kept
ready for questions. Which part grows depends on the paper: the approach for a method, setup
and construction for a benchmark, results and explanation for a study of a phenomenon, the key step of
the argument for theory.

## Talk

**1. Order.** That of the table above. Introduce the instance early and use it again to explain the approach: one
example carried through costs the listener less than three. Say the answer within the first two minutes; the
rest shows why to believe it.

**2. Length.** As few slides as carry the argument: title, instance, question, how it was tested, two or three results,
takeaways with limits. That is about eight for a talk of ten to twelve minutes, however much the paper holds. A slide earns its place if the next one cannot
be understood without it. Definitions go into the setup slide, the compared conditions into the row names of the result table, numbers beside the
figure they belong to; breakdowns, controls and checks are backup, at most five or six, each for a question that will be asked.
Do not fill the minutes given: what is left over goes to questions. Speech fills nine tenths of the time: about 130 English words or
230 Chinese characters a minute.

**3. Speech first.** Write what is said for each slide, as one speaks, and the sentence that leads to the next. Where
only "next" fits, the order is wrong. The author says it in their own words; notes are a net.

**4. A slide.**
- One point; the title states it as a claim ("What enters the draft stays"), not a topic ("Results").
  The titles read in a row are the argument.
- Method and setup slides may hold more than one glance takes in, but are walked through in a visible order: first the
  input, then the steps. If needed, two or three slides that build up.
- **A figure of the paper** was drawn to be read in the hand. Show it large and alone, or one part of it at a time; its smallest text
  has to come out at 14 pt or more. If it does not, draw it again with less in it.
  Say what the axes are, then point at the one thing to see, which stands beside it in words.
- **The main table** is shown, cut to the rows and columns that are spoken about, with the ones that matter marked,
  the baseline first and which direction is better. Name the measure and the number of cases on the slide.
- Citations as (Name, year), small, where a claim or a baseline comes from.
- Page numbers, so that a question can point to a slide.

**5. The end.** One slide with two or three takeaways, limits among them or just before, and where to find paper and code. It stays
up during the questions.

**6. Questions.** They are half of the impression. Write down the ten most likely, the unpleasant ones first: is the measure
sound, is the baseline strong, does it hold elsewhere, what about the case that ... (the reviews of the paper are the best source). Each gets an answer of
two sentences and, where a number or table settles it, a slide after the last one, marked `backup`.

**7. Another length** comes from the same source by leaving slides out, never by speaking faster.

## Poster

People come by, decide in seconds, and then stand there with the author and ask. So it must let itself be found, be
read alone in three minutes, and serve as the picture one points at while explaining.

| Distance | What is read | Size on A0 |
| --- | --- | --- |
| passing by, 4 m | title, and the finding in one sentence | above 80 pt |
| standing, 1.5 m | headings that are claims, the shape of the figures | above 44 pt |
| in talk, 0.7 m | text, axes, table | above 24 pt |

- **Head**: title, authors, affiliations, venue, a code to the paper; below it the finding as one sentence, the largest thing after the title.
- **Body**: the parts of the table above, in three or four columns read downwards, numbered if the order is not plain. Problem and question
  left, approach in the middle and widest if it has the overview figure, results right, takeaways and limits last.
- **Figures and tables take half of the area or more.** Each has a heading that says what it shows and one or two lines on how to
  read it. The overview, the main result and the instance are always there.
- 300 to 500 words in all, in lines of at most a dozen words. No abstract. Three short bullets do what a paragraph does in the paper.
- What one points at most stands at eye level, in the upper half; references and thanks at the very bottom, small.
- Equal gaps, one grid, blocks aligned; no boxes inside boxes. An empty patch the size of a block means that a figure can be larger.
- **What is said**: one minute (problem, question, answer, one figure), then "do you want to see how we measured it?"; three minutes for those who stay. Write both.
- Print it on A4: what cannot be read there at arm's length is too small. Scan the code from the print. Fonts embedded, drawings as vectors.

## Making them

A page with one `<section>` for each slide or poster and the speech in its `<aside>` (`assets/slides.html`, `assets/poster.html`). Then

    uv run scripts/make_pages.py talk.html --out talk.pdf --sheet sheet.png --notes talk.txt --minutes 12
    uv run scripts/make_pages.py poster.html --out poster.pdf --sheet poster.png

- Figures come from the paper's PDFs as SVG, so they stay sharp and are never drawn twice:
  `make_pages.py --svg figs/*.pdf --out folder`.
- `{{Name}}` in the page is filled from the paper's own file of numbers with `--numbers numbers.tex` (may be given twice):
  no number is typed a second time.
- It stops at text that is too small, at things that leave the page and at speech that is too long, and prints the titles in
  a row. Text inside the figures it cannot see: look at the sheet, and at the smallest figure in full size.
- A PDF opens everywhere. If the author will edit in PowerPoint or Keynote, or the venue gives a template, build a native file there, with
  real text boxes and speaker notes. Do not hand over a file whose slides are pictures.

Put both into `launch.json` as pieces, so that names and numbers are compared with the paper. They pass when
- a fresh reader given only the slides tells the question, how it was tested, the main results and one limit;
- a fresh reader given the poster as small as it looks from afar says what it is about and what was found;
- somebody of the field has asked questions, and each has an answer or a slide;
- the author has given the talk aloud once, with a clock.

Show the author the titles in a row and two or three finished slides before doing all; for the poster, the grid with the figures in place.
