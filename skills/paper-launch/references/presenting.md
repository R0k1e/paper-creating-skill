# Talk and poster

Both have what the paper lacks: a person standing beside them. The picture shows, the
person explains, and nothing is written there because the person might forget it. A talk
or poster is the paper's finding told again, never its pages made smaller. (A deck
about a person's own work, for an interview, is `personal-brand`.)

Start when the numbers are final. Ask the author, or look up, before drawing: how
long, for whom, in what room, and for a poster the size and orientation that the
organisers give. The poster's size waits for them; its content does not.

## Talk

**1. One thing to take home.** Write the sentence a listener should repeat to somebody the next
day; it is the sentence of `launch.json`. What does not lead to it is left to the paper:
most experiments, all settings, the list of related work.

**2. The order.** A listener cannot turn back, so each slide answers the question the last one
left.

| Step | The listener now | Share |
| --- | --- | --- |
| one case, from its start to the surprise | sees what is wrong, and cares | 1/5 |
| how common it is: the strongest number | knows it is not an accident | 1/10 |
| what one would think, and why that is not it | wants the reason | 1/5 |
| the reason or the method, on the same case | understands it | 1/4 |
| what it changes, and what it leaves | believes it | 1/5 |
| what to do tomorrow | takes it along | the rest |

No outline slide, no slide of motivation in bullets. The same case comes back all the way through. For a
method the middle grows, for a benchmark the case is one of its questions.

**3. Speech first.** Write what is said for each slide, as one speaks: short sentences, "we", no
symbol read aloud. About 130 English words or 230 Chinese characters fill a minute; plan for nine tenths of the time. Then
write the sentence that joins each slide to the next. Where only "next" fits, the order is
wrong. The author says it in their own words; the notes are a safety net, not a script to be read.

**4. A slide.**
- One point, and its title says it as a claim in at most two lines. The titles alone, read in a row, tell
  the talk.
- Something to look at: the case, a drawing, one plot. Words on it are labels, or what somebody in the
  case says. A slide full of sentences is read, and the speaker is not heard.
- What appears in steps is several slides that differ in one thing. No effects.
- A result is one comparison, drawn large. A table of the paper is not pasted: keep the
  two or three numbers that are spoken. Say what the axes are before what they show.
- What each number is a share of, and compared with what, stands beside it.
- The colours and names of the paper, one strong colour with one meaning: what is unwanted and what
  is lost by mistake do not share a red. Much empty space, but around the content, not all of it below.
- Fill the height left under the title: enlarge the case before adding to it. A slide with only a number and
  a sentence takes a simple picture of the share, one mark for each case.

**5. The last slide** stays up during the questions: the sentence, the picture, a link that can be read or
scanned. Not "Thank you" and not "Questions?".

**6. Questions.** Write down the ten that will come, the unpleasant ones first (`paper-writing` review
reports are a good source), each with an answer of two sentences. For three or four of them a slide
stands after the last one, marked `backup`.

**7. Shorter and longer versions** come out of one source by leaving slides out, never by
speaking faster. Know beforehand which slide goes first if time runs out.

## Poster

It hangs among hundreds, and people pass with a glance. It is read from three distances, and
has to work at each before the next.

| Distance | Time | They see | Size on A0 |
| --- | --- | --- | --- |
| passing by, 4 m | 3 s | the finding as a sentence, and one picture that shows it | above 90 pt |
| standing, 1.5 m | 30 s | how common, why, what helps: three or four blocks, each headed by a claim | above 36 pt |
| in talk, 0.5 m | minutes | the evidence one points at; the link | above 24 pt |

- **The headline is the finding**, not the title. Title, authors and places stand smaller beside it: they are
  how one finds the paper again.
- **One picture takes a third of the area**: the case at its turn, large enough that its few words can be
  read from where people stand. Figures of the paper were drawn for the hand; draw them again with less in them.
- Under 250 words. No abstract, no paragraph over three lines, no reference list. If it reads
  complete without the author, it is too full.
- The order of reading is seen at once: down the columns, or around the picture. Blocks
  are held together by space, not by boxes.
- A third stays empty.
- A code to scan, at least 5 cm wide, beside the words that say what one gets. Scan it from the printed page.
- **What is said beside it**: thirty seconds (the case, the surprise, the number), then a question to the
  visitor; two minutes for those who stay. Write both.
- Print it on A4 before printing it large: what cannot be read at arm's length there cannot be read
  standing in front of it. Fonts embedded, drawings as vectors, no thin light grey.

## Making them

Write a page with one `<section>` for each slide or poster and the speech in its `<aside>`
(`assets/slides.html`, `assets/poster.html`). Then

    uv run scripts/make_pages.py talk.html --out talk.pdf --sheet sheet.png --notes talk.txt --minutes 10
    uv run scripts/make_pages.py poster.html --out poster.pdf --sheet poster.png

- `{{Name}}` in the page is filled from the paper's own file of numbers with `--numbers numbers.tex`: a
  number is never typed a second time.
- It stops at text that is too small, at things that leave the page and at speech that is too long, and
  prints the titles in a row. Read them as a story; look at the sheet after every change.
- A PDF opens everywhere and keeps drawings sharp. If the author will edit the slides in PowerPoint or Keynote, or the
  organisers give a template, build a native file there instead, with real text boxes and speaker
  notes. Do not hand over a file whose slides are pictures.

Put both into `launch.json` as pieces, so that names and numbers are compared with the paper. They pass when
- a fresh reader given only the slides tells the finding and the reason for it;
- a fresh reader given the poster as small as it looks from afar says what was found;
- the author has spoken the talk aloud once, with a clock, and changed what did not come easily.

Show the author the titles in a row and two rough slides before finishing all; for the poster, two layouts that
differ in the picture.
