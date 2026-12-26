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

15 to 40 seconds. A stranger who knows nothing of the paper should be able to say what
was found, and want to know more.

**1. The idea.** A clip is made only if something in the paper happens in time or over many
cases: a thing stays, spreads, breaks, is lost. Find that verb and let it be seen
happening. Sentences that fade in are slides, and are read faster on a page. What a
video can do and a figure cannot:

| Means | Shows |
| --- | --- |
| time-lapse | how it came about |
| the camera pulling out | that the one case is one of hundreds |
| everything moves but one thing, or the reverse | what is stuck, what is lost |
| winding back | the end first, then how it got there |
| all cases changing at once | what an intervention does, and what it leaves |

**2. The first frame is the cover.** It is what a stopped video, a list or a shared link
shows. Alone, it says what the clip is about: the surprise in three to eight large
words, the one object the story is about with its fault already visible, and the
name of the paper, small. Held for about two seconds. Never an empty stage, a
title card or a moment that only makes sense later.

**3. The story.** One case from start to end: who does what for whom; what goes wrong; the
turn that makes it surprising; that it is common; what helps, and what it leaves;
the name. Something changes every one or two seconds.
- The name of the paper is spoken at the moment the viewer sees what it means, not
  for the first time at the end. It names the problem; the remedy need not fit under it.
- Where the obvious fix fails, show it failing: that is why the paper's remedy is needed.
- The end answers the cover: what to do now, in one line, beside the name.

**4. Clean, but not abstract.** These pull against each other, and both are needed.
- *Clean*: an empty background, two or three things that are known at once, one thing
  moving at a time, one strong colour with one meaning from first to last. No legend,
  counter or second measure. For every thing on the screen ask what is lost
  without it.
- *Concrete*: whoever acts is named ("AI agent", "the customer"), and what they handle
  shows a few short real words, above all the part that matters. Grey bars and bare
  shapes are right only when a thing has become one of many.

**5. Voice and words.** A narrator says what a picture cannot: who, why, how often. One
short spoken sentence for each step, in the words one would use to a friend, 60 to 90 in all.
Write it first; the picture then runs to its clock, and rests while a sentence ends. Never
say in words exactly what is being seen, nor show something the voice does not reach.
Many watch without sound, so the same sentence stands below as one quiet line of
subtitle. On the picture itself stand only a few words: what somebody says, one
number. Let the author choose the voice from two or three samples; an open speech
model runs on the author's machine and nothing is sent away. A cloned or
imitated voice of a real person is not used without that person's consent.

**6. True.** The case is a recorded one, shortened, and the crowd is drawn from the results, one
mark for each case, by a script. Look at the data before writing the line over it: what
one expects to see happening may not be there. Numbers follow the paper's own rule of
counting. A number does not roll from one value to the next: stopped half-way it reads as a
result. The first number heard sets the impression of the whole work: open with the
strongest true one, the one a stranger finds good without an explanation. A
stricter count follows, with what makes it strict; it is not left out. Cases that the remedy leaves wrong stay in the picture, and a cost that the
clip leaves out is told to the author and stands in the README.

**7. The author chooses.** Two or three ideas that differ in what is seen moving, as rough
moving versions, with a recommendation; then finish one. Pace, music, effects and
manner come from the subject and the author's taste, not from an earlier clip.

It passes when
- a fresh reader given the cover alone says what the clip is about;
- given eight moments without the subtitles, they still see what goes wrong and what
  changes; with the subtitles, they tell the finding and what the marked part is;
- it has been played once in a real player, picture and sound, from start to end.

**Making it.** `window.sound(ctx)` in the page schedules voice and sounds on the clock of the
picture, so nothing has to be aligned by hand. Recordings need a licence that allows
it; keep their list, and that of the speech model.

Write it as a page with `window.seek(t)` (`assets/clip.html`), then
`uv run scripts/make_clip.py clip.html --sheet sheet.png` and look at the sheet
until eight still moments tell the story; only then `--out clip.mp4` and
`--cover cover.png@SECONDS`. An mp4 (H.264) under 10 MB is accepted nearly
everywhere; make a square one with `--size 1080x1080` only if a place needs it.

A recording of a screen is right when the thing itself is a tool: cut the waiting,
enlarge the part that matters, no cursor wandering about.
