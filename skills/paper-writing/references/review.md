# Review

A review has two passes. The first asks what the paper says to someone who
knows nothing of it; the second asks whether it meets this skill. They need
different readers, because whoever has seen the whole paper supplies what a
paragraph or a figure leaves out, and so cannot see that it is missing.

## Pass 1: cold reads

Each cold reader is an agent started fresh that gets one piece of the paper
and nothing else: no skill, no title of the project, no other piece, no hint
of what the piece should say. Extract each piece into its own empty folder and
start the reader there, outside the project: started inside it, an agent also
loads the project's memory and instructions, which can give the paper away.
The briefs are fixed.

| Piece | Brief |
| --- | --- |
| First paragraph of the introduction | "This opens a research paper in FIELD. You know the field, not the paper. Read one sentence at a time. After each, write what you now think the paper is about and what you must ask to know which things it means. At the end: what does it study, what does it leave out, and which of your questions are still open?" |
| Title alone | "This is the title of a research paper in FIELD. What is it about, what do you think it found, and what else could it mean?" |
| Title and abstract | "Retell the paper in three sentences. Then list each term or number you could not place." |
| Each main-text figure, without its caption | "Say in one sentence the point of this image. If it makes more than one, list them. Then: what did you notice first, and what did you have to guess?" |
| Title and main table with its caption, nothing else | "You skim papers title first, then the main table. What is compared, and which row is the baseline? What does each measure mean, which direction is good, what is perfect? What came out, with numbers? What in the caption do the numbers contradict? What could you not understand?" |
| The PDF, whole | "Summarise this paper." A second reader: "Is this worth my time? Look as briefly as you can." |
| Introduction | "In one sentence each, from the text alone: what kind of thing is this about, why care, what is unknown and why can existing work not settle it, what was done and what do we now know? Then list each sentence you had to reread or guess at, and why." |
| Setup | "Describe one run from start to end and what is measured from it. What does each measurement show, and what can it not? Which terms are unexplained? What would you, as a reviewer, not yet trust?" |
| Each main result | "What is claimed, on what evidence, and what else could explain it? What is missing for you to believe it?" |
| Related work | "For each paragraph: what did earlier work do, and how does this paper differ? Which work is closest, and is the difference clear and fair? Which sentences claim too much?" |

Compare each answer with the story file. An answer that differs, a question
about the scope still open after the first sentence, a second point in a
figure and a guess are findings. Cold readers report what happened to them;
the writer decides the remedy.

**After a change.** A review holds only for the text it read. A piece that was
rewritten is read cold again by a new reader; a change to the idea, the title
or a main result reopens every layer that states it. Say which parts have been
reviewed in their present form and which have not.

## Pass 2: review against the skill

The reviewer is an agent started fresh, given this skill and the paper
(sources and compiled PDF), and nothing of the conversation, the plan or the
writer's own account. It edits nothing. It reads every file of this skill and
the whole paper, judging organization and synthesis as well as facts. It reads
the layers from the top and reports on each before opening the next: the
title, writing down what the paper claims; the abstract, against the title;
the introduction, against the abstract; the body, against the introduction.
What it expected from a layer and did not find in the next, and what a layer
holds that `SKILL.md` section 4 excludes, are findings. The story file comes
after this reading, and the sentence-level checks after that.

The brief is fixed and is not rewritten per paper: "Review the paper at PATH
(sources and compiled PDF) against the skill at PATH, following pass 2 of its
references/review.md. Read-only. Report each finding with its location, the
rule it breaks and the text at fault." The writer adds only the paths and the
decisions the author has fixed, as statements of what the paper intends. A
list of concerns, a summary or a procedure of one's own steers the reviewer
away from the standard.

Findings of both passes are filed under the highest of the five steps at
fault, and reported in the order of the steps: a figure with no relation is a
fault of the medium, not of its colours.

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
| Stumbles on one passage | expression: paragraphs and sentences |

## Checks

Read the whole paper once per group. Each check says how to test a rule; the
rule itself is in the files named.

**Reader and idea** (`SKILL.md` 2, 3)
- The cold reads of the first paragraph and the introduction left no question
  about the scope open and answered the four questions, in order. Nothing in
  the first paragraph assumes more than the reader knows on arrival.
- The idea fits in one sentence, and every finding follows from it. The title,
  abstract, introduction, contributions, section titles and conclusion say the
  same. It holds for every subject the paper reports, or says for which.

**Story** (`SKILL.md` 4, `craft/sections.md`)
- The story file exists and matches the paper; the story table is filled.
- Each paragraph of related work names the link of the chain it guards, runs in
  the order of the chain and ends on what this paper takes up; the closest
  work is easy to find, and its authors would accept how it is described.
- No result that could come out either way without changing the paper is
  written as its main claim.
- Write out the chain of the abstract and of the introduction, one clause per
  sentence. Every sentence starts from what the previous one ended on, and the
  two chains run in the same order.
- Each layer holds only what it may: run `scripts/check_layers.py ABSTRACT.tex
  INTRODUCTION.tex` for the mechanical part.
- For each group of items, write its organizing structure in one sentence;
  "the order we found them" and "one tip per finding" fail. Every grouping is
  mapped onto the others in one stated place and in the overview figure.
- Join the links of the chain with "so" or "but"; report each pair where only
  "also" fits.
- Fill the table of echoes from the paper itself; report every empty cell and
  every result nothing prepared.
- Section openings alone read as the argument; every module has a motivation
  and a place in the evidence; every section that defines something runs from
  an example to the formalism.
- Every optional section has a reason, and every appendix item is reached from
  the main text.

**Telling** (`thinking/telling.md`)
- Name the hook, the handle and the one number. The cold reader of the title
  and abstract repeated them.
- Results and claims live up to the hook as a whole, and each word of praise
  has its evidence beside it.

**Solidity of the evidence** (`thinking/experiments.md`)
- What does the reader learn that they did not know? Point to the result, and
  to the expectation it departs from.
- Cover the numbers in each results paragraph. Report each one that then says
  nothing: it reads its table aloud. For each main result, say where the
  effect is concentrated, why it arises, what was checked to know that, and
  what the reader should now do differently.
- What shows that the problem is real outside the authors' setting and is not
  removed by the obvious fix?
- Rebuild the evidence table from the paper alone, one row per claim. Report
  each claim with no comparison, each whose strongest doubt is unanswered, each
  that no result could contradict, and each experiment that serves no claim.
- Are the strongest baselines there, under a fair protocol, with standard
  metrics, on data hard enough to prove the point? Does every key design have
  an ablation?
- Is the setting realistic where the claim needs it, the method free of
  per-scenario tuning, and its benefit larger than the complexity it adds? Is
  the cost of the gain measured and stated wherever the gain is?
- Every percentage has its denominator, every difference relied on its
  interval, every unequal count its reason.
- A knowledgeable reader could reproduce the work from the paper and the
  appendix. Settable properties are described as settable, and unusual
  settings are explained.

**Medium** (`SKILL.md` 5, `thinking/figures.md`, `craft/drawing.md`)
- Write the chain with the carrier of each link. Report a central claim with no
  display, a display that carries no link, and one that stands before its
  question is raised or a page after it is discussed.
- For each figure and table, write its claim, its relation and what is lost
  without it. The cold reader stated the claim, and only that one.
- Blurred until no word can be read, each still shows its main line. The subject
  is drawn as itself, not as text in boxes, and every colour has a stated reason.
- The figures and tables, read in order without the text, tell the story. The
  set covers the central claims, with no two answering the same question, and
  names, order and colours fixed in Figure 2 hold in all that follow. There is
  one main table with the baseline marked and a known scale, its breakdowns are
  in the appendix, the text quotes it in its own unit, and neighbouring results are
  not all shown in the same form.
- The prose beside a display does not recite it, and the appendix has text for
  each of its tables, none of which repeats another's runs.
- Each figure has been looked at on the compiled page at 100% and in grey: its
  text is readable, the first thing seen is its claim, and no difference rests
  on colour alone.
- All figures have been looked at together on one sheet
  (`scripts/build_figures.py --sheet`): one typeface, one
  drawing style, and each word, colour and icon with one meaning, the same as
  in the text.
- Every caption has the four parts in the same order, and explains every mark.
- Words inside every figure match the text; the text interpreting it is beside
  it. `scripts/check_figures.py` reports nothing.

**Expression** (`craft/sentences.md`)
- Paragraph openings alone read as the argument.
- Read the abstract and introduction one sentence at a time: each has a
  nameable job, answers the question the previous one raised, and implies
  nothing the paper does not mean. Then the first and last sentence of every
  paragraph in the body.
- List every concept with its variants and keep one. List every name that
  comes from the code or the team, and every abbreviation and coined word:
  each is defined at first use, or gone.
- For each pronoun and compressed phrase, write the expanded sentence and
  check that the text says it.
- List every sentence that denies, concedes or limits something, and apply the
  test of `SKILL.md` section 4 to each: a defense goes, a fact that changes the
  claim is stated with its number beside the claim. Then list what the results
  show and the abstract, introduction and conclusion leave out: would a reader
  who found it feel misled?
- No promise or trace of development.

**Evidence** (`craft/evidence.md`; for proposals, `craft/sections.md`, Abstract)
- List the claims of the abstract and introduction and mark the basis of each:
  a citation, or the section and number that support it (the text need not
  point to it). None is stronger than its basis; each causal word ("causes",
  "shapes", "fixes") rests on an intervention; proposals read as proposals.
- Every number matches its source, and every cross-reference resolves.
- `scripts/check_citations.py` reports nothing, and every sentence about a
  cited work has been checked against that work.

**Layout** (`craft/layout.md`)
- The parts marked "every word" there have been read on their own, one
  sentence at a time, after the last edit to them.
- The pages each part takes are measured and compared with "Space" in
  `craft/layout.md`; the main claims have the most room.
- `scripts/check_layout.py` reports nothing, `scripts/check_tightness.py`
  finds no loose column in the main text, and every page has been looked at.

## Acting on the findings

- **Verify first.** Check each finding against the paper. One that only
  restates a rule mechanically, where the argument does not depend on it, is
  dropped, not escalated to the author.
- **Close every finding.** A split into must-fix and optional ranks findings;
  it does not license leaving the optional ones. Every verified finding is
  fixed in the same pass, from the highest step down. One is left open only
  for a reason that can be stated: the author has decided the point, the
  evidence does not exist, or the fix would break a higher rule (the page
  limit, a claim's basis). It is reported with that reason. "Lower priority",
  "optional" and "ran out of time" are not reasons. A point is the author's
  decision only when the author said so in words; an inference from a related
  decision is not one. The same holds for a pass of one's own: a list of known
  problems handed to the author is unfinished work.
- **Report once.** Settle everything the writer can settle before reporting,
  and bring only the author's choices to the author.

## How much to check after a change

A check is repeated only over what the change could have affected.
- After a local edit: rebuild, run the layout and figure scripts, and reread
  the edited passage with every place that states the same claim or term.
- After a first paragraph, an introduction or a figure is rewritten: its cold
  read again, with a new reader.
- After a new or changed sentence about a cited work: check that sentence
  against the work; `scripts/check_claims.py` lists exactly those sentences.
- Both passes in full are for a first complete draft and for a structural
  revision, one that changes the central idea or reorders the argument. They
  are not rerun after wording, consistency or layout fixes, nor after a claim
  is restated, a paragraph cut or a sentence moved. When unsure whether a
  change is structural, it is not.
