# Icon, cover, clip

They are seen by people who are passing by, small, without sound, among many. The
look is that of the paper's figures: same typeface, colours by meaning, icons
(`paper-writing`, `references/craft/drawing.md` and `scripts/icons.py`).

## Before drawing

Write down the one thing somebody should have understood when it has gone by. It is
the turn of the story (what one expects, and what happens instead), shown on one
case. A clip that explains the method, or shows a title, authors and logos first,
has lost them.

## Icon

It marks the pieces as belonging together: in front of the name, on the cover, as
the small picture in a browser tab. A paper needs a mark, not a brand.
- Draw the name or the turn, with one thing in it that is out of the ordinary: a page
  with one line in the wrong colour, a sieve with one hole too many.
- Two colours, no text, no gradient, thick strokes, one square SVG drawn by hand
  or from open icons, whose licence is kept.
- Test it at 16, 32 and 128 pixels, on white and on dark. At 16 it is still a shape.
- Show the author three that differ in idea, not in colour.
- A generated picture seldom fits: it is not a vector, cannot be corrected in one spot
  and looks like everyone else's.

## Cover

One still, 16 by 9, that works without the clip: the case at its turn, six to ten
words, the icon. Read it at a width of 320 pixels. The same picture, cropped to 2 by 1,
is what links show when they are shared.

## Clip

10 to 30 seconds, understood without sound.

**Why a moving picture.** It is made only if something in the paper happens in time or
over many cases: a thing grows, stays, spreads, breaks, moves from one to another.
Slides with sentences that fade in are the usual failure: the viewer reads, and would
have read faster on a page. Find the verb of the paper ("stays", "forgets", "drifts")
and let it be seen happening. What a video can do and a figure cannot:

| Means | Shows |
| --- | --- |
| time-lapse | how it came about, step by step, in seconds |
| the camera pulling out | that the one case is one of hundreds |
| everything moves but one thing, or the reverse | what is stuck, what is lost |
| winding back | the end first, then how it got there |
| all cases changing at once | what an intervention does, and what it leaves |

**Real material moves best.** Play the recorded steps of a real run and the real results,
one mark for each case, drawn from the data by a script, not an illustration of them.
It is particular to this paper, and nobody can doubt it. Look at the data before
writing the line over it: what one expects to see happening may not be there.

**Attention.** The first second shows the strangest true thing, large, not a title or a
calm beginning. Something changes every one or two seconds, one thing at a time, and
the eye is led by size, colour and movement.

**Clean.** Movement tells it, not text. An empty background, two or three shapes a viewer
knows at once, one strong colour with one meaning, kept from the first second to the
last. Text on a page becomes grey bars; only the line that matters is marked. No
legends, counters, labels or second measures: what needs a legend is drawn too
richly. Many cases may fill the screen when each is the same simple shape. For every
thing on the screen ask what is lost without it, and take out what is not missed.

**Words** are few, a dozen or two in the whole clip: up to four at a time, next to a picture
that already says it, away from what is to be seen, for a second and then a quarter of a second for each word. The last picture
is the name and where to find it, for two seconds.

It passes when
- with the captions hidden, a viewer still sees that something goes wrong and what changes;
- a fresh reader, given eight stills and nothing else, tells the finding and not only the topic;
- every number is the paper's, counted by the paper's own rule, and the effect looks no
  stronger than it is: cases that the remedy leaves wrong stay in the picture.

**The author chooses the idea.** Two or three ideas that differ in what is seen moving, not
in wording or order, each as a rough moving version or a sheet of moments, with a
recommendation. Finish the one chosen.

**What belongs to this paper.** Pace, sound and manner come from the subject and the
author's taste, not from this page or an earlier clip. Sound is added only when the
author wants it: `window.sound(ctx)` in the page schedules it on the clock of the
picture. Use recordings whose licence allows it, and keep their list.

Write it as a page with `window.seek(t)` (`assets/clip.html`), then
`uv run scripts/make_clip.py clip.html --sheet sheet.png` and look at the sheet
until eight still moments tell the story; only then `--out clip.mp4` and
`--cover cover.png@SECONDS`. An mp4 (H.264) under 10 MB is accepted nearly
everywhere; make a square one with `--size 1080x1080` only if a place needs it.

A recording of a screen is right when the thing itself is a tool: cut the waiting,
enlarge the part that matters, no cursor wandering about.
