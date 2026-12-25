# The places it appears

Rules of these services change. What is said here about them was looked up in
December 2026; look it up again on their own pages before planning a date.

## arXiv

- **The signed version.** Authors, affiliations, contact, thanks, links to code and
  page on the first page. The venue's template without its submission header and
  line numbers. Title, abstract and numbers as in the paper; if it has been
  accepted, say where.
- **The sources are public.** Anyone can download them, comments included. Strip
  comments, notes to authors, unused figures and old sections:
  `scripts/check_release.py REPO --tex FOLDER`. Compile once from exactly the files
  that are uploaded.
- **The form.** Abstract as plain text without commands, title with the capitals
  protected, comments field ("12 pages, 5 figures. Code: ..."), main category by
  who should read it, one or two cross-lists, licence (CC BY 4.0 lets others reuse
  figures; it cannot be taken back).
- **Who may submit.** A first paper in a field needs an endorsement: since January
  2026 an institutional address alone is no longer enough; it takes an earlier
  paper in the field that the account has claimed, or a person who vouches.
  Find out weeks before.
- **When.** Papers received by 14:00 US Eastern time are announced at 20:00, from
  Sunday to Thursday; Friday afternoon to Monday 14:00 comes out on Monday. Holidays
  shift it, and moderation can hold a paper. The version of the first day is the one
  most people open.

## Hugging Face

- Once the paper is announced, open `huggingface.co/papers/ID`; it is indexed when
  asked for. Claim authorship, which a person confirms, so do it the first day.
- Submitting to Daily Papers is open to those who have claimed a paper, and is for papers
  of the last few days. A co-author with a claimed paper can submit.
- Add the clip as media: the first video or GIF is the cover in the list. Most papers near
  the top have one.
- Link the paper in the cards of data, models and demos. Open the discussion with
  something useful, such as what to try first, and answer there.

## Project page

One static page, one screen that suffices:
- the name, the sentence, the authors, the links (paper, code, data);
- the clip or the one case, large;
- the thing to use, with a button that copies it.

Below it: the main result as one picture, two or three findings of one sentence
each, the limits, how to cite. Same colours and icons as the figures. It reads
well on a phone, needs no framework, loads nothing from elsewhere that it can do
without. Give it a title, a description and a sharing picture, since those are what a
link shows elsewhere and what search engines and agents read. Numbers and claims
stand as text, not only in pictures.

## Something to try

What people can use is passed on more than what they can read. Ask what is the
smallest thing that gives the benefit of the paper: a prompt to copy, a skill, a
command, a demo on one example. Say what was tested and in what form: if the tool
differs from what the paper measured, its numbers do not carry over.

## Posts and messages, if the author wants them

| Place | Form | Take care |
| --- | --- | --- |
| X, LinkedIn | the case, the clip, one number, what to do, the link | the first line and the picture decide |
| A Chinese platform | starts from an experience readers share; written anew, not translated | each has its own form |
| Hacker News | "Show HN" only for something that can be tried; an article goes in as a link | no asking for votes; text written by the person, not generated |
| Reddit, forums | the finding as a topic to discuss | the rules of each forum |
| Newsletters, media | two sentences, the clip, the link, to a named person | they want a story, not an abstract |
| Authors you build on, makers of tools it concerns | one by one, with what it means for their work | no mass mail |

Attention brings readers; it does not reliably bring citations. In a controlled
experiment over three years, papers that were tweeted were downloaded about three
times as often at once, and not cited significantly more (Branch et al., PLOS ONE, 2024).

No bought or traded votes, no second accounts, nothing hidden for search engines
or agents.

## The day

Everything is ready before the preprint is submitted, except its identifier.
1. Preprint announced: put the identifier into repository, page, cards and citation.
2. Repository public, release made, page online. Open each signed out.
3. Hugging Face: index, claim, submit, add the clip.
4. Posts and messages, if any, pointing to the page.
5. Stay for two days to answer; fix what newcomers stumble on.

A later version of the paper updates every piece: run `check_launch.py` with the new PDF.
