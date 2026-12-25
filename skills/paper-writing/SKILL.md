---
name: paper-writing
description: Write, restructure or review a research paper or technical report to top-venue standard. Use when drafting or revising any part of a paper (abstract, introduction, method, evaluation, related work, figures, layout) or when asked whether a paper reads as mature. Covers argument, structure, experiment design and setting, coherence, tone, numbers, citations, figures and typesetting; not literature search.
---

# Paper writing

A paper tells one story to a skeptical, busy reader: the argument for one
idea. Everything in it either advances that argument or leaves. A paper argues
with evidence; an essay says what a paper cannot; documentation helps a user
act. None is a copy of another.

## 1. The model

A paper is worked out in five steps. Each follows from the one above it and is
not opened until that one is settled.

| Step | What is settled | What it decides |
| --- | --- | --- |
| 1. **Reader** | who opens the paper, what they know on arrival, what they should remember | every choice below |
| 2. **Idea** | the one sentence the paper argues for | what stays and what goes |
| 3. **Story** | how each layer of the paper answers each of the reader's questions | what every part says, and that all parts say the same |
| 4. **Medium** | what carries each link of the story: prose, a figure or a table | the set of displays, where each stands, and what the prose beside it still has to say |
| 5. **Expression** | sentences, statement of evidence, drawing, layout | how little effort the rest costs the reader |

Work goes down the steps; diagnosis goes up. A complaint about expression
("this sentence feels wrong", "this figure is ugly") is first tested as a
fault of the steps above it, because polishing step 5 cannot repair step 1. A
change made at any step is carried down through all the steps below it.

## 2. Reader

The reader arrives cold. They know the field, but not which part of it the
paper is about, why that part was chosen, or any word the authors use among
themselves. The writer cannot feel this gap, having lived in the scope for
months. So write it down before the prose: who the reader is, what they know
on arrival, what they must know by the end of each paragraph of the
introduction, and the one thing they should be able to say long after reading.

The reader comes with four questions, in this order. A later one makes no
sense while an earlier one is open.

| Question | The reader asks | Answered when they can say |
| --- | --- | --- |
| **Scope** | What kind of thing is this about? | which systems or data, doing what, for whom, and what is left out |
| **Motivation** | Why should anyone care? | who is harmed or held back, how, and one sign that it really happens |
| **Problem** | What is not known or not solved, and why is it still open? | the open question, and why existing work does not settle it |
| **Contribution** | What did you do, why should I believe it, and what do I now know? | the idea, the evidence, and the answer to the problem |

A reader who lacks the first two asks "why was I told that?"; one who lacks
the last asks "so what?".

## 3. Idea

The story is the argument for a single central idea, a reusable insight, and
the title communicates it. Several facets are one contribution only if one
idea joins them.

- The idea is a principle from which the findings follow, not their
  conjunction. A sentence of the form "A; B" or "A, but B" that strings
  findings together has not found it yet. The test: each finding can be
  derived from the sentence, and the sentence says something no single finding
  says.
- It is what motivated the work, not the artifact the work produced. The
  artifact is the consequence, and its parts follow from principles, never the
  reverse.
- It is not to be confused with an additional finding. The test: if this
  result had come out the other way, would the paper still stand? If it would,
  the result is extra: report it as it came, where it belongs, and let neither
  the title nor the chain depend on it. If it would not, it is a link of the
  chain and needs evidence to match.
- It is of one kind, clear by the end of the first page, and is judged by that
  kind: an insight (explains something that exists), a performance gain (does
  something better), a capability (does what could not be done) or an analysis
  (an instrument and what it reveals).

## 4. Story

**Layers.** The paper tells the story at several resolutions, and far fewer
readers reach each next one. Each layer therefore tells the whole story and
stands without the ones below it.

| Layer | Holds | A reader who stops here knows |
| --- | --- | --- |
| 0 | the one sentence | what the paper is about |
| 1 | title, main table, abstract, Figure 1 | what the paper claims |
| 2 | introduction | why it matters, what was done, where the evidence is |
| 3 | body | why each claim holds |

**The path of attention.** Attention is won before it is spent. Each stop
decides whether there is a next one:

| Stop | The reader does | So this stop |
| --- | --- | --- |
| 1. title, Figures 1 and 2, main table | glances, with no context, and forms a first impression | makes one point each, understood without the text; crowded means skipped |
| 2. abstract, introduction | checks whether the impression holds | gives the reason and the evidence for what was just seen |
| 3. body, its figures and tables | looks for why, and for doubts | answers them in the order they arise |
| 4. appendix | looks something up | is complete and easy to search |

Detail belongs at the stop where the reader has asked for it. The main point
returns at every stop, and each time adds something: the case in Figure 1, the
size in the main table, the reason in the introduction, the proof in the body. The
same sentence again is repetition; the same point carried further is emphasis.
Agents take another path: see `references/thinking/telling.md`.

The appendix is not a layer: it does not retell the story but is the base the
main text stands on.

**The chain.** The story is an argument of five or six links, one clause each.
It is found backward and written forward:
1. Start from the answer the reader should leave with, and ask what they must
   already accept to believe it. Ask the same of that, and go on until you
   reach something they accept on arrival.
2. Reverse the list. That is the order of the paper.
3. Join neighbouring links with one word. "So" and "but" carry an argument;
   "also" marks a list. Where only "also" fits, a link is missing, two links
   are one, or the item belongs under another link.
4. Take out each link in turn. If the ones after it still hold, it is not
   part of the chain and moves to where it supports one.
5. Write beside each link what will carry it: prose, a figure or a table
   (section 5). A paper is read twice, once by its displays and once by its
   prose, and both readings follow this list.

**The story table.** Every layer answers every question at its own size. The
story runs broad, narrow, broad: the scope is opened as wide as the audience
needs and no wider, the middle narrows to the idea and its evidence, and the
answer returns to the question at its full width. Fill this table for the
paper before writing.

| | Abstract | Introduction | Body |
| --- | --- | --- | --- |
| **Scope** | the field narrowed to the setting, in a sentence | first paragraph | problem definition |
| **Motivation** | why it matters, in a clause | what goes wrong, for whom, at what cost | problem definition |
| **Problem** | the open question | what is known, then the critical unknown | problem definition; related work for the detail |
| **Contribution**: idea | what the paper does, named by its technique | the idea and the contributions | method |
| **Contribution**: evidence | the findings | the principal findings | experiments |
| **Contribution**: answer | the findings, stated as the answer | the same | conclusion |

It holds when:
- every cell has content;
- a row uses the same terms in the same order in every column;
- what a higher layer states has support below, and what the body spends a
  section on has its sentence above;
- every echo below is in place.

In the abstract and the introduction the findings are the answer and need no
further sentence; a lesson for the field is added only where the paper argues
for one.

**Echoes.** Nothing raised early goes unanswered, nothing answered late
appears without setup, and the answer comes in the words of the question.
Fill in the right-hand column with the actual place:

| Raised | Answered |
| --- | --- |
| a question in the title | the introduction asks it of the case at hand, the conclusion answers it |
| the question of the abstract | the abstract itself, in plain words: yes, no, or how far |
| the setting of the first paragraph | the conclusion returns to it and says what has changed for it |
| the cost named in the motivation | the evidence shows it, or shows it reduced |
| the problem of the introduction | the results take it up part by part, in the same order |
| a hypothesis or prediction | the result that settles it, whichever way it went |
| the example of Figure 1 | the body explains its definitions on it, and a result says how common it is |
| the structure of Figure 2 | the order of the subsections and of the rows and columns that follow |
| each contribution | one section, and the figure or table that carries it |

An empty cell on the right is a promise not kept; a result with nothing on
the left came from nowhere. Either the early part is changed or the late one
goes.

**What each layer may hold.** Resolution is set by vocabulary as much as by
length.

| Layer | Holds | Does not hold |
| --- | --- | --- |
| Abstract | the field, the question, the system by name, the phenomena found, what follows; one or two numbers | symbols, parameter names, names of mechanisms or parts, terms the paper coins, how an experiment was run |
| Introduction | the terms the paper coins, each first said in plain words; the numbers that carry a finding | symbols, equations, an abbreviation or part named and not explained |
| Body | the formal definitions, symbols, parameters and all the evidence | anything the layers above did not prepare |

**Unfold, never collect.** Each layer is unfolded from the one above: title
and abstract from the one sentence, introduction from the abstract, body from
the introduction. An abstract assembled from the body's details is a summary
of the body, not the story at its own resolution.

**Synthesize, never enumerate.** Any group of things (problems, design parts,
findings, failure cases, analyses, guidance, related work, appendix sections,
the set of figures and tables) is organized by one model its items are
instances of: a mechanism, a lifecycle, a set of dimensions, a causal chain.
Name it, order the items by it, and derive what follows from the model, not a
separate tip from each item. A list is acceptable only when its items are
independent and the structure says so. The test: the reader can say in one
sentence why these items, in this order, and what they add up to. If not, no
rewording fixes it.

**One map across the groupings.** A paper has several groupings at once: the
problems, the parts that answer them, the factors varied, the stages analysed,
the failure types. Map each onto the others in one place, stated once in words
and drawn once in the overview figure, so the reader never works out which
problem a part answers. Two groupings of one thing are one grouping. Every
term that carries the map is defined where it first appears.

**One language, in words and in pictures.** The reader learns the paper's
language once, on the first pages, and reads the rest in it. One thing has one
name, one colour, one icon and one example; one name, colour or icon means one
thing; and lists keep one order. This holds across title, text, figures,
tables, captions and appendix, not only within one of them. The words in a
figure are the words of the text, and a colour that means "wrong" in Figure 1
does not mark the best method in Figure 4. Settle the language before drawing or
writing, as a short table in the story file: concept, word, colour, icon,
running example. A second word, colour or example has to earn its place by
meaning something else.

**Everything is a statement, and so is its absence.** The reader takes each
sentence, section, figure and number to be there for a reason, and reads the
reason. What is said is taken to matter or to be in doubt; what is left out is
taken to lie outside the claim, or, once found, to have been hidden; what
comes first and gets the most room is taken to matter most. So for whatever
is put in, ask what the reader will conclude from being told it, and for
whatever is left out, what they will conclude on finding out.
- A *defense* answers an objection nobody raised and changes no claim. It
  plants the doubt it denies, and goes.
- A *fact that changes the claim* (a cost, an exception, a prediction that
  failed) is stated once, plainly, with its number, where the claim is made,
  and the claim is worded to fit it. It is neither dropped nor trailed behind
  the claim as "though ...".

The test: take the sentence out. If the reader would then believe something
false, it stays; if only the writer feels less safe, it goes.

**The same shape at every scale.** Below the layer, the questions fold into
three: the context and the question it opens, the new content, the point. A
section, a paragraph and a sentence each take this shape, serve one function
and make one point.

## 5. Medium

Figures and tables are not added to a finished text. They are a second telling
of the story, the one most readers get, since they turn the pages before they
read them. So the medium is chosen link by link along the chain, before the
prose is written.

| Carrier | Does | Take it when |
| --- | --- | --- |
| **Prose** | reasons: because, so, unless | the link is an inference, a definition or one or two numbers. The default |
| **Figure** | shows a relation at once: contrast, order, trend, gap, trade-off | the link is something to be seen, or has to be remembered |
| **Table** | holds exact values to compare or look up | several systems meet several conditions, or a reader will cite the number |

1. **Give each link its carrier.** The links that are new or will be doubted get
   a display; those the reader already accepts get none. A central claim with
   neither figure nor table is the first place to add one, and a display that
   carries no link goes.
2. **Read the displays alone, in order.** They tell the whole story: what is
   wrong or surprising, how this paper sees it, each result, what resolves it.
   A gap is a link without a carrier; two that say the same are one.
3. **Divide the work.** The display holds the content and the numbers, the
   caption says how to read it and its one conclusion, the prose says why it
   is so and what follows. What one holds the others do not repeat, so
   a new display makes the text beside it shorter.
4. **Say what is seen** before drawing: the one sentence of the display, and
   what the eye takes from it when no word can be read. The two are the same,
   or the figure is wrong whatever its fonts and colours.

Section 7 says which display each part of the paper usually has;
`references/thinking/figures.md` how to plan the set and choose the kind;
`references/craft/drawing.md` how to draw it.

## 6. Expression

Expression serves the steps above and adds nothing of its own. What the
evidence is belongs to the story; how strongly it is stated and what it is
traced to belongs here. The rules are in `references/craft/`: titles and parts
in `sections.md`, sentences, terms and tone in `sentences.md`, claims, numbers
and citations in `evidence.md`, colour, size and drawing in `drawing.md`,
pages in `layout.md`.

## 7. What each part is for

| Part | What it does for the reader | Its display | It works when the reader |
| --- | --- | --- | --- |
| Title | decides whether to open the paper | | can guess the idea |
| Abstract | decides whether to read on | | can retell the story without the paper |
| Introduction | leads from arriving cold to the contribution | **Figure 1**, on the first page: the one case or plot that makes them care | says the figure's point without its caption, and answers the four questions, one sentence each |
| Problem definition | fixes what the claim covers | the example of Figure 1, taken further; rarely a new one | knows what is in and out of scope |
| Method, or how the study is built | makes the design read as inevitable | **Figure 2**: how it hangs together, one instance passing through. Then a zoom or an algorithm for the new part only | can say why each part is there |
| Setup | lets them trust the first result | at most one small table | knows what was compared with what |
| Main result | makes the claim believable, and for many decides whether to read the paper at all | **the main table**, or the plot of the central finding | from the title and the table alone, says what is compared with what, what a good number is and what came out |
| Further results | say why, how far, at what cost | one display per claim, each in the form of its comparison | the same, for each claim |
| Discussion | says what it means | none, or one that brings the results together | knows what to do differently |
| Related work | shows what is new | none, or one table of properties | can say how this differs from the closest work |
| Conclusion | leaves the answer | | can answer the question the paper opened with |
| Limitations | marks where the contribution applies | | knows when to use it and when not |
| Appendix | completes and lets others reproduce | the full tables, prompts and examples behind the main ones, each with its own text | was sent there by a claim in the main text |

A part whose purpose cannot be named is removed. How to write each is in
`references/craft/sections.md`.

## 8. How to work

The reference files are on two levels. `thinking/` settles what to say and
why a reader would care (steps 1 to 4); `craft/` settles how it looks and
sounds (step 5). Read a file when it is needed, not before; a reviewer reads
all of them.

| When | Read |
| --- | --- |
| **Thinking** (`references/thinking/`) | |
| finding the hook, making the story worth following and easy to retell | `telling.md` |
| planning experiments, choosing a setting, writing up results | `experiments.md` |
| planning the set of figures and tables, choosing the kind of each, Figures 1 and 2 | `figures.md` |
| **Craft** (`references/craft/`) | |
| writing the title or any part | `sections.md` |
| writing or revising sentences, terms, tone | `sentences.md` |
| stating results, numbers, claims about the world, citations | `evidence.md` |
| drawing: size, colour, diagrams, plots, tables, captions | `drawing.md` |
| dividing the pages, finishing the layout | `layout.md` |
| **Review** | |
| reviewing, or closing the findings of a review | `references/review.md` |

1. **Write the story file first**, beside the paper's sources, and keep it
   true. It holds, in this order: the reader and what they know on arrival;
   the one sentence; the title; the hook; the language (word, colour, icon,
   example for each concept); the story table; the echoes; the chain, with
   what each link takes from the one before and hands to the one after; for
   each link, its sentence in the abstract, the point of its paragraph in the
   introduction, its carrier, the sections and evidence behind it, and the
   appendix items it rests on; the table of the set, one row per figure or
   table (`figures.md`);
   and the evidence table of `experiments.md`, one row per claim, filled
   before the experiments are run. A paper without this file, or whose text
   has moved away from it, is not finished.
2. **Outline, then write**: one sentence for each planned paragraph, saying
   its role in the story, with the display it leans on beside it, before any
   prose. Sketch the displays at this point, and write the text around them. Start early, because writing shows
   what is not yet understood. Spend time where readers are: the title, the
   abstract, the figures and the outline first.
3. **Change from the top.** A change that touches the story (the reader, the
   idea, a link of the chain, a term, the strength of a finding) is made in
   the story file first, and every layer from the highest one affected
   downward is written again from it. One that arrives at a low layer (a new
   result, a reviewer's point) is carried up to the file before anything above
   that layer is edited.
4. **Rewrite, do not patch.** A unit every reader sees (the abstract, a
   paragraph of the introduction, a caption) is edited as a whole: write its
   chain again and rewrite it from the chain. A unit patched sentence by
   sentence keeps each sentence correct and loses the logic between them.
5. **Test on cold readers.** A reader can read a paper for the first time only
   once. Give drafts to readers who have not seen the work and ask what it
   says and where they got lost, which matters more than their corrections.
   Fix the paper; do not answer the reader.

**Working with the author.**
- Propose structural changes as one systematic plan and wait for approval;
  local wording, consistency and layout fixes can go straight in.
- Every check in the review is part of the work, not an option to offer: run
  it, including reading cited works against the sentences that cite them, and
  report what it found and what was fixed.
- When asked why a structure is the way it is, give its logic plainly, then a
  recommendation.
- Keep the author's own words out of the paper and its history.

## Sources of the model

The layered, self-similar structure follows Mensh and Kording, "Ten simple
rules for structuring papers" (2017); the order of the introduction (establish
the territory, establish the gap, occupy it) follows Swales' Create a Research
Space model (1990); the broad-narrow-broad sequence is the hourglass model of
the research article; the expectations for sentences follow Gopen and Swan,
"The Science of Scientific Writing" (1990); the rules on contributions,
intuition and readers follow Peyton Jones, "How to write a great research
paper"; the requirement that the end answer the beginning follows Schimel,
"Writing Science" (2012). The
counts for award papers come from the Best-Paper-Writing-Skill project
(gulucaptain, CC BY 4.0), which annotated 55 of them.
