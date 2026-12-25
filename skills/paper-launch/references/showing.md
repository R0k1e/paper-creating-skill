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

10 to 20 seconds, understood without sound, three or four scenes:

| Scene | Shows |
| --- | --- |
| 1. The situation | something the viewer knows, moving within the first second |
| 2. What goes wrong | the one change to look at, in the one strong colour |
| 3. The turn | what makes it surprising |
| 4. What helps, or what it means | the same picture again with the change; the name and where to find it |

- One case from start to end, in the same place on the screen, so that the eye sees
  what changed. Only one thing moves at a time.
- One line of text a scene, at most ten words, large enough for a phone (a twentieth of
  the height), on screen for a second and then a quarter of a second for each word.
- The first frame already makes sense, since it is what a stopped video shows; the
  last one stays for two seconds.
- Shorten a real case and say so in the paper's words; do not invent one, and do not
  show an effect stronger than it is. Where the paper's remedy often fails, the clip
  says "helps", not "solves".

**The author chooses the idea.** Before finishing one, make two or three that differ
in how the story is told (one case followed through; a claim in large type, then its
proof; two endings side by side), each as a sheet of still moments. Show the sheets
together with a line on each and a recommendation, and finish the one chosen.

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
