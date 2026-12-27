# Review

A check that lives only in the writer's memory is not done: it is forgotten in
a long session, and whoever wrote a sentence is the last to see what it leaves
out. So each check is a file with its answer written down beforehand, a reader
who does not know it, and a script that compares the two. The writer repairs
and runs it again, and does not come back to the author with a list.

| What is checked | By what | Counts as done when |
| --- | --- | --- |
| What a stranger takes from each piece | `scripts/cold_read.py`: fresh readers, and points written down before | every point is in every reader's own words, for the piece as it is now |
| Whether the abstract and the introduction each read as one line of thought | `scripts/check_flow.py`: the chain from the story file, readers who name what comes from nowhere or could go, and a blind choice against the version before | no sentence is without a link, none is named by most readers, and the old version does not win |
| Whether each sentence should be there at all, appendix included | `scripts/check_needed.py`: five readers per section strike what could go and what raises a doubt for nothing | no sentence is struck by most, or its reason to stay is written down |
| Rules a program can test: layout, figures, citations | the other scripts | they report nothing |
| Rules that need judgment | pass 2, a fresh reviewer; `findings.json` | no finding is open |
| All of it | `scripts/check_all.py review.json` | it prints "finished" |

## Pass 1: cold reads

Each reader is an agent started fresh in an empty folder that gets one piece of
the paper and one fixed question, and nothing else: no skill, no project, no
hint of the answer.

1. **Write the points first**, from the story file and not from the draft, into
   `review.json` beside the paper: for each piece, what a reader must be able
   to say after it. The format is at the top of the script. A point is a
   statement a reader would make in their own words, not a phrase to be found
   again.
2. **Run** `scripts/cold_read.py review.json`. It cuts the pieces out of the
   PDF:

   | Stop | Piece | What it imitates |
   | --- | --- | --- |
   | 1 | `title` | a person scanning a list |
   | 1 | `search` | someone with the problem, typing queries; words that many use and the title and abstract lack are listed |
   | 2 | `glance`: title, Figures 1 and 2 and the main table with captions, as pictures | the first look, with nothing read |
   | 2 | `table`, `Figure N` (without its caption) | whether each display speaks for itself |
   | 3 | `abstract`, `introduction` | a person deciding whether to read |
   | 3 | `front`: the first three pages, as text | an agent whose tool gives it text only |
   | 4 | `section: HEADING` | a skeptical reader of one section |
   | 3 | `skim`: the PDF | an agent that is handed the paper: "is it worth my time?" |
   | 4 | `summary`: the PDF | an agent that is handed the paper: "summarise it for me" |

   Two readers get each piece. A separate model compares their answers with the
   points and must quote the words that state each; the script checks the
   quotation, has every miss judged twice, and mixes in a point no answer can
   contain. Look at the pieces once (`--cut DIR`): a figure cut wrongly fails
   for no fault of its own.
3. **Repair** as `SKILL.md`, "Find locally, repair from the whole", says: the finding
   names the fault, the chain decides the place. Understanding every sentence is not
   the same as following them, so after any repair to the abstract or the
   introduction run `scripts/check_flow.py review.json` as well. A point that did not arrive, or something several readers did
   not understand, is a fault of the piece. Find the step at fault (below),
   rewrite the piece, build, run again: only what changed or failed is read
   again. After two failed repairs the fault is one step higher: the point is
   not in the story, or the piece carries too much.
   Points are of two kinds. What a reader must take away is a plain point. What only supports one
   (how a share is made up, a second example) starts with `detail: `; missing it is reported and does
   not fail the piece. Few pieces have more than five plain points; the kind is settled when the point is written.
4. **Do not repair the test.** A point is changed only when the story has
   changed. Points that were dropped stay in the log and are reported with the
   result. What a single reader stumbled on is printed as a note, to be weighed
   and not obeyed; the piece is not filled with explanations to satisfy it.
   What several stumble on is repaired, or kept in `review.json` with the
   reason, such as the place that answers it. A figure whose readers keep
   asking about one mark loses the mark. When a point is missed, read the
   answers in `review-log.json` before rewriting: the fault may lie in the
   judging or in the question.

The opening paragraph, the setup, the related work and the appendix are read
cold too, by hand, with these briefs:

| Piece | Brief |
| --- | --- |
| First paragraph of the introduction | "This opens a research paper in FIELD. You know the field, not the paper. Read one sentence at a time. After each, write what you now think the paper is about and what you must ask to know which things it means. At the end: what does it study, what does it leave out, and which of your questions are still open?" |
| Setup | "Describe one run from start to end and what is measured from it. What does each measurement show, and what can it not? Which terms are unexplained? What would you, as a reviewer, not yet trust?" |
| Each main result | "What is claimed, on what evidence, and what else could explain it? What is missing for you to believe it?" |
| Related work | "For each paragraph: what did earlier work do, and how does this paper differ? Which work is closest, and is the difference clear and fair? Which sentences claim too much?" |
| The appendix, with one claim of the main text | "Find what supports this claim. How long did it take, and is it complete?" |

## Pass 2: review against the skill

The reviewer is an agent started fresh, given this skill and the paper (sources
and compiled PDF), and nothing of the conversation, the plan or the writer's
own account. It edits nothing. It reads every file of this skill and the whole
paper, judging organization and synthesis as well as facts. It reads the stops
in order and reports on each before opening the next: the title, writing down
what the paper claims; the two figures and the main table; the abstract,
against these; the introduction, against the abstract; the body, against the
introduction; the appendix, against the claims that send a reader there. The
checks below come after, one group at a time; a fault found twice is reported
once, and a check whose file is not there (sources, story file) is named as not
done. What it expected from one and did not find in the next, and what a part
holds that `craft/sections.md` ("What each part may hold") excludes, are
findings. The story file comes after this reading, and the sentence-level
checks after that.

The brief is fixed and is not rewritten per paper: "Review the paper at PATH
(sources and compiled PDF) against the skill at PATH, following pass 2 of its
references/review.md. Read-only. Report each finding with its location, the
rule it breaks and the text at fault." The writer adds only the paths and the
decisions the author has fixed, as statements of what the paper intends. A list
of concerns, a summary or a procedure of one's own steers the reviewer away
from the standard.

The findings go into `findings.json`, each with the words at fault copied from
the paper; the format is at the top of `scripts/check_all.py`. Findings of both
passes are filed under the highest of the five steps at fault, and reported in
the order of the steps: a figure with no relation is a fault of the medium, not
of its colours.

## Where the fault is

| What the reader does | Step at fault |
| --- | --- |
| Asks "which kind of X do you mean?" | reader: the scope is assumed, not stated |
| Asks why something matters | reader: the motivation is missing |
| Cannot give a one-sentence summary | idea, title |
| Shows little interest | story: the problem in the introduction |
| Remembers items but not what they add up to | story: a list where a synthesis belongs |
| Asks "so what?" | story: the answer is missing |
| Does not agree with the conclusion | story: the evidence and its link to the claim |
| Is left with unanswered objections | story: the conclusion and the scope of the claim |
| Looks at a figure and sees nothing in particular | medium: no relation was chosen, or the form hides it |
| Skips a figure or a table | medium: too much in it, or no sign of what a good value is |
| Retells it right but cannot say what is new, or what to do | story: the introduction leaves it to be inferred |
| Stumbles on one passage | expression: paragraphs and sentences |

## Checks

Read the whole paper once per group. The rules are in the files named and are
not repeated here; each line says what to do to test them, and what to report.

**Reader and idea** (`SKILL.md`, "Reader", "Idea")
- Write the idea in one sentence and derive every finding from it. Does it hold
  for every subject the paper reports, or say for which? Is a result that could
  come out either way without changing the paper written as its main claim?
- Compare title, abstract, introduction, contributions, section titles and
  conclusion: report each place where they say something different.

**Story** (`SKILL.md`, "Story"; `craft/sections.md`)
- Does the story file exist and match the paper? Is every cell of the story
  table filled?
- Follow the main point through the five stops and write what each adds. Report
  a stop where it is missing and one that only says it again.
- Tick the seven items of "What the introduction tells", with the line of each.
- Write out the chain of the abstract and of the introduction, one clause per
  sentence. Does each start from what the last ended on, in the same order in
  both? Join the links with "so" or "but"; report each pair where only "also"
  fits.
- Fill the table of echoes from the paper itself; report every empty cell and
  every result nothing prepared.
- For each group of items, write its organizing structure in one sentence. "The
  order we found them" and "one tip per finding" fail. Where is it mapped onto
  the others?
- `scripts/check_layers.py ABSTRACT.tex INTRODUCTION.tex` reports symbols and
  names that come too early.
- Section openings alone read as the argument. Each paragraph of related work
  names the link it guards; would the authors of the closest work accept how it
  is described? Is every optional section needed, every appendix item reached
  from the main text? Does every module have a motivation and a place in the
  evidence, and every definition an example before it?

**Telling** (`thinking/telling.md`)
- Write the tension as "one would expect ..., but ...". Point to where the
  introduction raises it, Figure 1 shows it, a result bears it out and the
  conclusion settles it. Report each place where it is missing.
- Name the hook, the handle and the one number. Did the cold readers of title,
  glance and abstract repeat them? Which search words listed under `search`
  belong in the title or abstract?
- Set each word of praise beside its evidence. Would a reader who goes on to
  the results feel let down?

**Solidity of the evidence** (`thinking/results.md`)
- What does the reader learn that they did not know? Point to the result, and
  to the expectation it departs from.
- Cover the numbers in each results paragraph; report each one that then says
  nothing. For each main result, say where the effect is concentrated, whether
  it survives without the group or item that carries most of it, why it arises,
  and what the reader should now do differently.
- What shows that the problem is real outside the authors' setting and is not
  removed by the obvious fix?
- Rebuild the evidence table from the paper alone, one row per claim. Report
  each claim with no comparison, each whose strongest doubt is unanswered, each
  that no result could contradict, and each experiment that serves no claim.
- Go through "The evidence table" and "Writing it" there: the strongest
  baselines, a fair protocol, standard metrics, an ablation for each key
  design, tuning, cost, denominators, intervals, unequal counts. Is the benefit
  larger than the complexity the method adds? Could a knowledgeable reader
  reproduce the work?

**Medium** (`thinking/figures.md`, `craft/drawing.md`)
- Write the chain with the carrier of each link. Report a central claim with no
  display, a display that carries no link, one that stands before its question
  is raised or a page after it is discussed, and two that say the same.
- Read the displays in order without the text: do they tell the story? Fill the
  table of the set from the blurred sheet (`scripts/build_figures.py
  --squint`).
- Go through the five questions of "The main table".
- Look at each figure on the compiled page at 100% and in grey, and at all of
  them on one sheet (`--sheet`): report a colour, icon or word with two
  meanings, a difference that rests on colour alone, a mark no caption
  explains, a word the text does not use, and neighbours all in one form.
- Compare each caption with its four parts, and the prose beside each display
  with the display: report what is only recited, and each appendix table with
  no text or with runs another table already shows.
- `scripts/check_figures.py` reports nothing.

**Expression** (`craft/sentences.md`)
- Read the abstract and introduction one sentence at a time, then the first and
  last sentence of every paragraph in the body: name the job of each and what
  it implies. Report each with no job, and each that implies something the
  paper does not mean.
- List every concept with its variants and keep one. List every name that comes
  from the code or the team, every abbreviation and coined word: each is
  defined at first use, or gone. One used once is gone.
- For each pronoun and compressed phrase, write the expanded sentence and check
  that the text says it.
- List every sentence that denies, concedes or limits something, and apply the
  test of "Everything is a statement". Then list what the results show and the
  abstract, introduction and conclusion leave out: would a reader who found it
  feel misled? The introduction and the conclusion then say it. The abstract does
  only if one of its sentences is untrue without it, and then that sentence is
  reworded; a cost or limit is not appended to it.
- `scripts/check_needed.py` asks fresh readers, for every section and the
  appendix, which sentences they would strike. The writer does not decide this:
  whoever wrote a sentence finds a reason for it. A correct sentence that keeps
  needing repair is first tested for deletion.
- Report every promise and trace of development; `scripts/check_traces.py` finds the typical wordings, the rest is read.

**Evidence** (`craft/evidence.md`; for proposals, `craft/sections.md`,
Abstract)
- List the claims of the abstract and introduction and mark the basis of each:
  a citation, or the section and number that support it (the text need not
  point to it). None is stronger than its basis; each causal word ("causes",
  "shapes", "fixes") rests on an intervention; proposals read as proposals.
- Every number matches its source, and every cross-reference resolves.
- `scripts/check_citations.py` reports nothing, and every sentence about a
  cited work has been checked against that work.

**Layout** (`craft/layout.md`)
- The parts marked "every word" there have been read on their own, one sentence
  at a time, after the last edit to them.
- The pages each part takes are measured and compared with "Space" in
  `craft/layout.md`; the main claims have the most room.
- `scripts/check_layout.py` reports nothing, `scripts/check_tightness.py` finds
  no loose column in the main text, and every page has been looked at.

## Acting on the findings

- **Verify first.** Check each finding against the paper. One that only
  restates a rule mechanically, where the argument does not depend on it, is
  dropped, not escalated to the author.
- **Close every finding.** A split into must-fix and optional ranks findings;
  it does not license leaving the optional ones. Every verified finding is
  fixed in the same pass, from the highest step down. One is left open only for
  a reason that can be stated: the author has decided the point, the evidence
  does not exist, or the fix would break a higher rule (the page limit, a
  claim's basis). It is reported with that reason. "Lower priority", "optional"
  and "ran out of time" are not reasons. A point is the author's decision only
  when the author said so in words; an inference from a related decision is not
  one. The same holds for a pass of one's own: a list of known problems handed
  to the author is unfinished work.
- **Settle it without asking.** Whatever the rules and the evidence decide, the
  writer decides: find, repair, run the check again. Only three things go to
  the author: a change to the central idea, the title or a claim; evidence that
  does not exist and would cost new experiments or money; and a conflict with
  something the author has decided. The other repairs go on meanwhile.
- **Report once**, when `scripts/check_all.py` prints "finished" or only such
  questions are left: what was wrong, what was changed, the last output of the
  script. "Checked" without that output is not a report.

## How much to check after a change

A check is repeated only over what the change could have affected.
- After a local edit: rebuild, run the layout and figure scripts, and reread
  the edited passage with every place that states the same claim or term.
- After a first paragraph, an introduction or a figure is rewritten: its cold
  read again, with a new reader.
- After a new or changed sentence about a cited work: check that sentence
  against the work.
- After any changed sentence or number: `scripts/check_needed.py` first, so that
  no evidence is sought for a sentence that goes; then `scripts/check_claims.py`
  lists what has to be checked again, and nothing else.
- Both passes in full are for a first complete draft and for a structural
  revision, one that changes the central idea or reorders the argument. They
  are not rerun after wording, consistency or layout fixes, nor after a claim
  is restated, a paragraph cut or a sentence moved. When unsure whether a
  change is structural, it is not.
