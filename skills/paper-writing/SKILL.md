---
name: paper-writing
description: Write, restructure or review a research paper or technical report to top-venue standard. Use when drafting or revising any part of a paper (abstract, introduction, method, evaluation, related work, figures, layout) or when asked whether a paper reads as mature. Covers argument, structure, coherence, tone, numbers, citations, figures and typesetting; not literature search.
---

# Paper writing

A paper tells one story to a skeptical, busy reader: the argument for one
idea. Everything in it either advances that argument or leaves. A paper
argues with evidence; an essay says what a paper cannot; documentation helps
a user act. None is a copy of another.

## 1. The model: one story at four resolutions

The rules on structure in sections 2 to 6 follow from this model. Start from
it when writing and return to it when reviewing.

**One idea.** The story is the argument for a single central idea, a
reusable insight, and the title communicates it. A reader should be able to
state it in one sentence long after reading. Several facets are one
contribution only if one idea joins them. The idea is a principle from which
the findings follow, not their conjunction: a sentence of the form "A; B" or
"A, but B" that strings findings together has not found the idea yet. The
test: each finding can be derived from the sentence, and the sentence says
something no single finding says.

The central idea is what motivated the work, not the artifact the work
produced: the artifact is the consequence, and its parts follow from
principles, never the reverse.

Make clear early which kind of contribution the paper is: an insight (it
explains something that exists), a performance gain (it does something
better), a capability (it does what could not be done) or an analysis (an
instrument and what it reveals). The reader judges it by that kind.

**Synthesize, never enumerate.** Every part of the paper is organized by a
structure that explains its items, not by the order in which they were found
or measured. Before writing any group of things (gaps, design parts,
findings, failure cases, analyses, guidance, related work, appendix
sections, and the figures and tables of the main text and the appendix taken
together), find the one model that the items are instances of: a mechanism,
a lifecycle, a set of dimensions, a causal chain. Name it, order the items by
it, and let each item take its meaning from its place in it. Then derive
what follows (implications, guidance, design choices) from the model, not
from each item separately: one model with consequences, never one item with
one consequence. A list is acceptable only when its items are genuinely
independent and the structure says so; "we found A; we found B; we found C",
or a finding paired with its own tip, is a list that has not yet been
thought through. The test: can the reader say in one sentence why these
items, in this order, and what they add up to? If not, the synthesis is
missing, and no rewording fixes it.

**One map across the groupings.** A paper usually has several groupings at
once: the gaps it names, the parts it builds, the factors it varies, the
stages it analyses, the failure types it finds, the components responsible
for each part. Each grouping must be mapped onto the others in one
place, stated once in words and drawn once in the overview figure, so the
reader never has to work out which gap a part answers or which factor
affects which stage. Two groupings that describe one thing (for example the
two sources of one cost) are one grouping, not two. Every term that carries
the map (such as stage or cost) is defined where it first appears. Draw the
overview by this map, not as a list of components.

**Layers.** A paper tells one story at several resolutions, and far fewer
readers reach each next layer. A higher layer therefore has to stand without
the ones below it.

| Layer | Holds | A reader who stops here knows |
| --- | --- | --- |
| 0 | The central idea, in one sentence | what the paper is about |
| 1 | Title, abstract, Figure 1 | what the paper claims |
| 2 | Introduction | why it matters, what was done, where the evidence is |
| 3 | Body | why each claim holds |

Each layer tells the whole story, and each is unfolded from the layer above
it: the title and the abstract from the one sentence, the introduction from
the abstract, the body from the introduction. A layer is never assembled by
collecting what the layer below contains; an abstract built from the body's
details is a summary of the body, not the story at its own resolution.

The appendix is not a layer. It does not retell the story: it is the base
the main text stands on, and each of its items is reached from a claim
there.

**What each layer may hold.** The resolution of a layer is set by its
vocabulary as much as by its length.

| Layer | Holds | Does not hold |
| --- | --- | --- |
| Abstract | the field, the question, the system by name, the phenomena found, what follows; one or two numbers | symbols, parameter names, names of mechanisms or parts, terms the paper coins, how an experiment was run |
| Introduction | the terms the paper coins, each first said in plain words; the numbers that carry a finding | symbols, equations, an abbreviation or part named and not explained |
| Body | the formal definitions, symbols, parameters and all the evidence | anything the layers above did not prepare |

**The story file.** The layers are kept in one file beside the paper's
sources, written before the prose and kept true while revising. It holds, in
this order: the one sentence; the title; the chain, five or six steps of one
clause each, with what each step takes from the one before and hands to the
one after; and, for each step, its sentence in the abstract, the point of
its paragraph in the introduction, the sections and evidence that carry it
in the body, and the appendix items it rests on. A paper without this file,
or one whose text has moved away from it, is not finished.

**Change from the top.** A change that touches the story (the idea, a step
of the chain, a term, the strength of a finding) is made in the story file
first. Then every layer from the highest one affected downward is written
again from the file. The abstract and the introduction are generated from
the chain each time; a sentence is never inserted into the old text of
either. A change that arrives at a low layer (a new result, a reviewer's
point about one section) is carried up to the file before anything above
that layer is edited.

**Five slots.** In each layer of the main text the story runs through the
same five slots, broad at both ends and narrow in the middle:

1. **Context**: the field and what is known, opened as wide as the audience
   needs and no wider.
2. **Gap**: what is still unknown or unsolved, and why that matters.
3. **Idea**: the insight that closes the gap, and the contribution named by
   its technique.
4. **Evidence**: what shows that it works.
5. **Takeaway**: the answer the evidence gives to the question the paper
   opened with. In the abstract and the introduction the findings, stated as
   that answer, fill this slot; neither needs a further sentence, and a
   lesson for the field is added only when the paper argues for one. The
   conclusion states the answer on its own.

A reader who lacks the context asks "why was I told that?"; a reader who
lacks the takeaway asks "so what?". Each layer holds the slots at its own
size, and sections 2 to 4 say how:

| Slot | Abstract | Introduction | Body |
| --- | --- | --- | --- |
| Context | the field, in a sentence | establish the territory | problem definition |
| Gap | the open question | establish the gap | problem definition; related work for the detail |
| Idea | what the paper does | occupy the gap: the idea, the contributions | method |
| Evidence | the findings | occupy the gap: the principal findings | experiments |
| Takeaway | the findings, as the answer | the findings, as the answer | conclusion |

**Projection.** Because the layers are projections of one story, they echo
each other. Fill this table for the paper before writing, and keep it true
while revising:

- Every cell has content.
- A row uses the same term and the same order in every column.
- Whatever a higher layer states has support in the layer below, and whatever
  the body spends a section on has its sentence above.

Claims, terms, examples and tensions raised early are answered later, and
nothing answered later appears without setup. The end answers the beginning:
the takeaway is stated in the terms the context and the gap set up. The
appendix has no column; it is checked by reach, each item from a claim in the
main text.

**The same shape at every scale.** Below the layer, the five slots fold into
three: the context with the gap it opens, the new content, and the point. A
section, a paragraph and a sentence each take this shape, and each serves
one function and makes one point.

## 2. Layer 1: title, abstract, Figure 1

**Title.** It states the central idea. Draft it early and return to
it; a title that no longer fits shows that the story has moved.

**Abstract.** A complete story on its own, in the five slots: the field
narrowing to the open question and the gap, with why it matters; then what
this paper does, named by its technique and not its details; then the
findings, which answer the question the abstract opened with. It may end
on them. A closing sentence stays only if it says, in plain words, what the
findings imply for the reader; the paper's one sentence is never appended
as a slogan or aphorism, in the abstract or anywhere else. A short line
that sounds like a motto ("X is not Y.") and is not derived by the sentence
before it is cut. Its usual failure is giving
results before the reader can understand them. With several contributions,
one sentence each: what it is and what it gives. Keep at most one or two
numbers, and only ones that carry a finding; bookkeeping numbers (runs,
items, per-split values, counts out of counts) belong in the body. Aim for
about 150 to 200 words and about six sentences, and keep within the venue's
limit; an abstract that grows past that is carrying detail its chain does not
need. The craft
is in naming each technique so that the reader never feels a jump.

The abstract and the introduction are read as wholes, and their wholeness
comes first. When a local demand (a definition, a caveat, a reviewer's
point, a line of layout) conflicts with the chain of either, the chain wins
and the demand is met in a lower layer. The chain of both is worked out
sentence by sentence before either is written: for every sentence, what it
takes from the one before and what it hands to the one after. The
introduction follows the abstract's chain in the same order, each step
grown into a paragraph.

Three rules for the abstract, because every reader sees it:
- *One chain.* Before writing it, list its steps, one clause each, so that
  each step starts from what the previous one ended on (the setting; what is
  missing in it; what we propose; why that is possible; what we built; what
  it achieves). One sentence per step. A sentence that is not a
  step of the chain belongs in the introduction.
- *The lowest layer that needs it.* A detail (the name of a part, an
  analogy, the name of a dataset or model, a second number) enters the
  abstract only if the chain breaks without it. A part is named in the
  abstract only if the abstract uses the name again.
- *Whose claim it is.* What the paper proposes is written as a proposal (we
  propose, we argue); the indicative is kept for what the field accepts and
  for what the paper measures. A proposal written as a fact reads as common
  knowledge, and the contribution disappears. Never supply a general
  principle to make a framing sound complete: every principle stated in the
  abstract or introduction is one the body argues.

**Figure 1** is the teaser: see Figures.

## 3. Layer 2: introduction

Think backward, then write forward: first answer which problem is still
unsolved and why, what the contribution is, why it works at root and what new
insight it brings; then write from the field toward that answer. The
introduction narrows in three moves.

**Establish the territory.** State the problem and why it matters in plain
terms, before any term the paper coins: what goes wrong, for whom, and
what it costs. Give the territory room: the first paragraph is what the
field accepts (what these systems now do, with citations), and the notion
the paper turns on is introduced after it, in general terms first. A
concrete example then illustrates that notion; it never opens the
introduction and never stands in for the general statement. This is not a
literature review.

**Establish the gap.** Narrow paragraph by paragraph: each gives its context,
what is known, and then the critical unknown, and the last unknown is the one
this paper removes.
- State each shortcoming of prior work as its own sentence: what it lacks
  and what cannot be done as a result. Several shortcomings packed into one
  sentence, or named only as "the first, the second, the third", cannot be
  told apart.
- A gap is a limitation plus its technical reason. Discuss prior work only
  around the gap the paper closes, and say for each what fails
  and why.
- Credit what predecessors achieved before naming their shortcomings. Credit
  given to others takes none from the paper.
- The statement of the gap sets what the reader expects the paper to
  deliver; deliver exactly that.

**Occupy the gap.** State the idea, what was done and the principal findings.
- Do not present the method as a patch on a naive baseline; that reads as
  incremental and spends the reader's curiosity. State the gap, then
  the idea.
- Do not dress a simple pipeline in abstractions to make it look new; explain
  the real mechanism. New names without mechanism create an illusion of
  novelty that reviewers punish.
- Give the novel part the most space.
- Write the contributions first: they drive the whole paper, and the body
  exists to substantiate them. Each is a claim that could be refuted, in one
  sentence with at most one number, and points forward to the section that
  supports it. Enumerate them when they are naturally separate; never pad to
  a count or split one derivation into items.
- Forward references from the narrative replace a paragraph that lists the
  sections.
- A claim the paper sets out to test is stated as a hypothesis, in positive
  form; the results then say where it holds. It is not rewritten into the
  shape of the result.

## 4. Layer 3: body

Each section is the story in small: it opens by saying why it follows from
the last and what it will establish, gives the support, and closes on what
has been shown. Titles of sections, results and figures state what they
establish.

**From the example to the formalism.** A section that defines something
builds it in steps, each prepared by the one before: a concrete example;
the intuition the example shows; the formal definition, with every symbol
explained; the property the paper relies on, as an equation; and the
parameters that set it. A section never opens on a tuple or an equation.
The same example is carried through the section, so the reader maps each
symbol to something already seen.

**The order of justification, not the order of discovery.** How the idea was
reached (the first attempt, the failure that prompted the next, the moment of
realization) is not how it is argued. Take the most direct route a reader
can verify: the problem, why it is hard, the principle that resolves it, the
design that follows, the evidence. A discarded approach appears only if it is
a baseline the reader would otherwise propose, stated as an alternative and
why it fails. What motivates the design is a property of the problem that
the reader can check, not the moment it was noticed.

**Problem definition.** It states the scope: the settings, data and
assumptions the claim covers.

**Method.** Before writing, answer for each module how it runs, why it is
needed and why it works.
- Derive, don't list. Ground the problem in a field or principle that already
  solved its analogue, and derive the design from it. A derived design reads
  as inevitable; a listed one reads as arbitrary.
- Intuition comes first: a reader who has it can follow the details, and one
  who skips the details still keeps something. Introduce the idea with an
  example, then give the general case.
- The overview paragraph says what is given and what is produced, the core
  contribution, where the overview figure is, and what each subsection
  covers.
- Each module gets its design (input, steps, output), its motivation (a
  concrete failure without it, kept apart from implementation detail) and its
  technical advantage. Explain a component in the same sentence that names
  it.
- Give the simplest design that works. Complexity added to look publishable
  makes the reader doubt that the method generalizes; what the reader needs
  is why and when something works, not how much work it took.
- Describe what the artifact can do, then what this paper chose and why: a
  length, budget or size that can be set is introduced as settable, followed
  by the value used. A chosen value is never presented as a property of the
  artifact.

**Experiments.** They answer three questions: is the method better than the
strongest baselines under a fair protocol; which design causes the gain,
shown as the difference when it is removed or replaced; how far it reaches,
in harder or out-of-distribution settings.
- The section opens by saying what each experiment tests in the argument.
  Each claimed contribution maps to an experiment that validates it, and each
  module or key parameter to an ablation.
- Results are a sequence of statements that connect to support the central
  idea. Each paragraph says which question it answers, gives the data and
  the logic, and ends on the answer; later paragraphs build on earlier
  conclusions.
- After each number, say what it means and where it comes from (mechanism,
  condition, trend), and connect it back to the central idea. Never just "better":
  say where and why.
- A case where the method stops working is shown only when one arises
  naturally and its cause is clear; it marks the boundary, and no experiment
  is built to find one.
- Tables do the comparison for the reader: never make them hunt for which
  rows to compare, and repeat a baseline row if that helps. The caption says
  what the table is; the prose, on the same page, says what it shows. A
  table that compares systems on properties uses marks (yes, in part, no),
  with the wording in the caption; cells full of phrases are not read.
- Setup, protocols and full tables are supporting material and go short or
  to the appendix. Chronology, "we then ran" and "Table N shows the results"
  sentences go entirely.

**Related work.** Two to four topics. For each: the common approach, its
limitation relevant to this paper's gap, and how this paper differs.
Group by technique, not by year; use technical, not promotional, language;
do not hide the strongest baselines; explain the improvement rather than
listing every flaw. Unless the venue's convention says otherwise, the full
discussion comes after the idea: before it, the reader cannot follow a
compressed comparison, and it stands between the reader and the idea.

**Optional sections.** A section the venue does not require (an ethics
statement, a broader-impact note, an acknowledgement of tools) appears only
when it says something the reader needs that no required part says; it is
not added by default.

**Conclusion and limitations.** The problem, the idea, the strongest
evidence, and what it changes: how the gap was filled and what that says
about the larger problem the paper opened with. It may close with a short
outlook, stated as a direction, not as a promise of work or an admission of
what is missing. Limitations state where the contribution applies: what it
is built for, what it assumes and what it does not handle, each judged
against what the paper claims to be. A property the paper never claims (a
system paper that does not claim security or distribution, say) is not a
limitation to list. They are not an inventory of the study's size, such as
how many models, datasets or runs it used, which the experiments already
report, and not a list of its defects.

## 5. The appendix

The main text argues; the appendix completes. Detail that supports but does
not advance the argument belongs here, where completeness matters more than
polish.
- Every item is reached from a claim in the main text, and nothing the argument
  depends on lives only here.
- A knowledgeable reader can reproduce the work from the paper and the
  appendix.
- Every design choice a reader would not assume (a missing feature, a
  restricted tool, an unusual default) is stated as a setting, with what it
  is for, in one sentence. The appendix is enough for a setting the argument
  does not rest on; unexplained, it reads as an oversight.

## 6. Paragraphs and sentences

These describe what readers expect. A writer may depart from one on purpose,
for effect; the rules that hold without exception are in section 7.

**Paragraphs.**
- The first sentence sets the topic, the middle carries the new content, and
  the last sentence is the point to remember. Open with a claim, not a
  procedure. Paragraph openings read alone give the argument.
- Each paragraph answers the question the previous one raised.
- One subject is treated in one place; only the central idea returns.
  Parallel content takes parallel form.

**Sentences.**
- One sentence, one thing: keep observation, hypothesis, method and effect
  apart.
- The verb follows its subject closely, and the action is in the verb.
- The start of a sentence holds whose story it is and the old information
  that links backward; the end holds the new information to stress. A
  sentence is too long when it has more candidates for stress than places to
  stress them, whatever its word count.
- Give the context before asking the reader to consider anything new.
- Prefer the active voice and plain words.
- A sentence says who does what to what. Every pronoun has one referent the
  reader can point to, and a participle or noun that names an act ("designed",
  "the reuse") has its actor and object stated or plain from the same
  sentence. Shortening a sentence to fit the page must not remove them: a
  phrase the writer can expand in their head but the reader cannot is not
  shorter, it is unfinished.
- Anticipate how each sentence could be challenged and answer with a fact or
  a citation.

**Every sentence has a job.** A reader should be able to say why a sentence
is where it is. Three tests, applied sentence by sentence:
- *The job.* Name what the sentence does for the argument: it sets up what
  the next one needs, states a claim, supports one or draws its consequence.
  A sentence whose job cannot be named, or whose removal costs the reader
  nothing, is removed.
- *The question.* After each sentence, write down what a reader now wants to
  know. The next sentence answers that. A sentence that answers some other
  question is an insertion: it belongs where its question is raised, or
  nowhere.
- *The same between paragraphs.* The last sentence of a paragraph raises the
  question that the first sentence of the next one answers.

**What a sentence implies.** A reader assumes that whatever is said was
worth saying, and reads meaning into the choice.
- *Saying.* To mention a thing is to tell the reader it matters or is in
  doubt. A condition attached to a claim implies that the claim fails without
  it; a caveat implies a weakness; a denial implies that someone would
  assert the opposite. Before keeping a sentence, ask what a reader infers
  from being told it, and keep it only if that inference is intended.
- *Not saying.* What a paper leaves out is read as outside its claim. A topic
  that is not part of the claim is left out, not disclaimed; a disclaimer
  brings it in.
- *How.* The verb sets the strength of a relation or a claim (taken from or
  inspired by; shows or argues; does or can), and it is chosen for the
  strength that is true. Order and space signal importance: what comes first
  and what gets the most words is read as what matters most.

## 7. Rules that cut across layers

**Evidence and claims.**
- State each claim at exactly the strength its evidence allows. Organize the
  exposition so that each part maps to the evidence that supports it.
- Keep causal and correlational evidence apart: a pattern seen across
  subjects is an association, and only an intervention shows a cause, for the
  subjects it ran on. The title and the central idea claim only what holds across
  the evidence; an explanation supported by one subject or one intervention
  is offered as an explanation, not stated as the finding.
- Every number traces to one source of truth, and every derived artifact
  copies it; when a number is wrong, fix how it is produced, not only where
  it appears.

**Tone.**
- State facts at their strength and stop. No pre-emptive caveats, no
  apologies, no answers to questions nobody asked, no promises.
- State a result by what was measured, in positive form ("non-inferior in
  three settings"), not by what did not happen ("significantly worse in
  none"), and never define an experiment by what it is not.
- Never raise a problem that does not exist: check the data before
  disclosing an inconsistency, and drop it if the data shows none.
- Confidence comes from having closed what reviewers punish: a module
  without motivation, a contribution anyone could predict, an unrealistic
  setting, a method that needs tuning per scenario, a missing strong
  baseline, data too easy to prove the point, a claim with no number behind
  it.

**The finished work, not its history.** The paper describes the method, data
and results as they stand. Development and operations leave no trace: no
commit hashes, draft versions, internal dates, server or cluster names,
reruns, failures met along the way, or labels such as "archived" or
"frozen". A rule is stated as a rule, not as the correction of an earlier
bug; a decision as the plan and its reason, not as the path to it. The only
process that appears is what reporting norms require, such as a deviation
from a pre-declared plan or which runs were excluded and why, stated plainly
as method.

**Logic and interruption.**
- Connectives must not invent logic: no "to this end" without a stated goal,
  no "first ... second" for parts with no order. A link that is obvious only
  to the writer is a gap for the reader.
- A parenthesis interrupts the sentence. Use it to introduce an abbreviation
  or symbol, or to cite; anything else becomes its own sentence, moves to a
  caption or the appendix, or goes.

**Every claim has a basis.** A claim about the world outside the paper (what
a field does, how other systems work, what is known) rests on a citation. A
claim of the paper's own rests on its argument or its evidence. In the
introduction the contribution list says where each claim is argued; the
prose does not also carry section pointers, and a citation there is attached
to the one statement it supports, not gathered at the end of a sentence to
show coverage. A way of describing others' work that the paper introduces (a
distinction, a model of prior systems, a term for what they share) is the
paper's own claim: it is presented as the paper's description and argued,
not asserted as a fact about the field. A statement of what prior systems
or benchmarks do or lack is argued with evidence a reader can check, such
as a comparison stated property by property, each entry read from the
work; citing the works being characterized is not that evidence.

**Terms and notation.**
- Every term the reader meets is common usage or defined where it first
  appears. This covers abbreviations, short names (of models, systems,
  conditions) and words the paper coins; the abstract and the body each
  define what they use, since either may be read alone. Names from the code,
  the infrastructure or the team's jargon are replaced with plain words.
  Three kinds of name are kept, each defined where it first appears: a
  concept the paper introduces on purpose and uses repeatedly; a term of an
  established model the system follows, with the model named and cited once
  so that the reader knows where its vocabulary comes from; and, where an
  appendix documents a released system, a name the reader will meet in its
  code. Any other internal name, and any used only once, gives way to plain
  words. The test is whether a reader outside the team would have written
  the sentence that way.
- Each concept has one term, and recurring lists keep one order across text,
  equations, tables and figures. A second word for the same thing makes the
  reader look for a second meaning.
- The members of a grouping are named in parallel: all of them have names,
  or none. Two named members beside a third described in a clause read as
  two things and a remark.
- Italics mark a term where it is defined, and nothing else. A word set in
  italics for emphasis sends the reader looking for its definition.
- A part is named by what it is, not by one of its consequences. When parts
  are not parallel, say how they relate instead of listing them side by side.
- Each symbol, label, table and figure costs attention; keep it only if it is
  used and could not be said more simply. A formal definition uses symbols,
  not italic word abbreviations, explains every symbol in one place, and
  states the property the paper relies on as an equation, not only in prose.

**References.** Every reference is a real work whose authors, title, year and
venue match its record, cited in its published version when one exists, and
every claim attributed to it is one the work actually makes. A reference that
cannot be found is removed, never guessed at.

**Typesetting.** A reviewer sees the pages before reading a sentence, and
ragged pages read as an unfinished paper. Use the full page budget, end no
paragraph on a few words, leave no empty space at column bottoms, and place
every figure and table beside the text that discusses it. Line and page
breaks depend on the engine that builds the PDF: check the layout on a PDF
built the way the reader's copy is built (the venue's or the shared
project's engine), not on another engine's output.

## 8. Figures

The first figures alone should convey the idea.

- **Figure 1 is the teaser.** On the first page, it shows the problem and the
  idea side by side (before/after, their way/our way) so that a reader who
  stops there still knows what the paper claims. In two-column venues it is
  usually a one-column figure at the top of the right column; in one-column
  venues, a full-width figure under the title or the first paragraph.
- **Figure 2 is the overview.** Full width, early in the method. It shows the
  system's parts and the flow of one step, labelled with the same names and
  symbols as the text, numbered where the text walks through it, and laid
  out in the order the method presents its parts. Further figures zoom into
  one part or show one result each. Figure 1 and Figure 2 show the same
  parts under the same names and symbols; a part that the overview draws is
  not missing from the teaser.
- **Results figures** each answer one question. Plot what the claim needs
  (for example score against cost with the frontier marked), not every
  available metric.
- **Captions stand alone, in a fixed order.** First a bold title that says
  what the figure or table is (what is plotted or listed, for which
  systems and data); then how to read it (panels, axes, markers); last, one
  sentence with the conclusion. A caption that opens with the conclusion
  leaves the reader not knowing what they are looking at. A reader who sees
  only the figure and caption understands both.
- **Vector, always.** Diagrams and plots are vector PDF (TikZ, matplotlib
  `savefig(..., format="pdf")`, or slides exported to PDF and cropped).
  Raster only for photographs and screenshots, at 300 dpi or more at printed
  size. Embed all fonts; avoid Type 3 fonts.
- **One visual language.** Same font family, palette, icon set, line weights
  and colour meaning across every figure; a part keeps its colour everywhere.
- **Little text inside.** Titles, labels and the single sentence the figure
  must say; explanation goes to the caption and the text. Text inside a
  figure follows the paper's terms and claims like any other text, and
  changes with them.

## 9. By kind of paper

The model does not depend on the kind of paper; these additions do.

**Analysis paper (benchmark, environment, measurement framework).** Its
contributions are usually the instrument, the evaluation and what it finds,
and the analysis experiments that explain the findings. The abstract says
what is built and what makes it controllable, what is evaluated, the
phenomena found, and what follows. Define the task formally, with symbols,
and state as an equation the property that makes it hard. Name every knob
that scales or controls it and the value this paper uses. Show what the
generator produces, such as the distribution of task types, inputs or
difficulty, in a figure in the body or the appendix. Give each
chosen distribution its reason (a standard model, a property it guarantees)
and each parameter value its source, stated as a fact the reader can check
(for example the cell of a reported grid it sits in and what holds there),
never an invented history of how it was picked.

## 10. Process

- Writing is part of doing the research, not only of reporting it: it shows
  what is not yet understood. Start early.
- Write the story file, then outline with one sentence for each planned
  paragraph, then write. Each paragraph has a role in the story before it has
  prose.
- Spend time where readers are: the title, the abstract, the figures and the
  outline first.
- A reader can read the paper for the first time only once. Give drafts to
  readers who have not seen the work and ask where they got lost; that
  matters more than their corrections. Read every criticism as a place where
  the paper can be made clearer, and fix the paper rather than answer the
  reader.

**Working with the author.**
- Propose structural changes as one systematic plan and wait for approval;
  local wording, consistency and layout fixes can go straight in.
- Every check in the checklist is part of the work, not an option to offer:
  run it, including reading cited works against the sentences that cite
  them, and report what it found and what was fixed.
- When asked why a structure is the way it is, give its logic plainly, then a
  recommendation.
- Keep the author's own words out of the paper and its history.

## 11. Review

**Who reviews.** The writer knows what was meant and reads it into the text,
so the review that decides is done by a reader without that knowledge: an
agent started fresh, given this skill and the paper (its sources and the
compiled PDF), and nothing of the conversation, the plan or the writer's own
account of the paper. It reads the whole paper, checks it against every
section of this skill, judging how the paper is organized and synthesized as
well as whether its facts are right, and reports each finding with its
location, the rule it breaks and the text at fault. It edits nothing. It
reads the layers in order, from the top, before it reads the paper as a
whole, and reports on each before opening the next: the one sentence and the
title alone, writing down what the paper claims; then the abstract alone,
checking that it tells that story, at that resolution, with nothing that
belongs to a lower layer; then the introduction alone, against the abstract
in the same way; then the body against the introduction. What it expected
from a layer and did not find in the next, and what a layer holds that the
table in section 1 excludes, are findings. The sentence-level checks come
after this reading. The reviewer's brief is fixed and is not rewritten per
paper. It reads: "Review the paper at PATH (sources and compiled PDF)
against the skill at PATH, following its Review section. Read-only. Report
each finding with its location, the rule it breaks and the text at fault."
The writer adds only the paths and the decisions the author has fixed, as
statements of what the paper intends; it adds no list of concerns, no
summary of the paper and no procedure of its own, since each steers the
reviewer away from the standard. The writer checks each finding against the
paper before acting on it. A finding that only restates a rule mechanically,
where the paper's argument does not depend on it, is dropped, not escalated
to the author.

**Close every finding.** A review's split into must-fix and optional ranks
the findings; it does not license leaving the optional ones. Every verified
finding is fixed in the same pass. A finding is left open only for a reason
that can be stated: the author has decided the point, the evidence does not
exist, or the fix would break a higher rule (the page limit, a claim's
basis). Each finding left open is reported with its reason, and "lower
priority", "optional" or "ran out of time" is not one. A point is called the
author's decision only when the author said so in words; an inference from a
related decision is not a decision. The same holds for a pass of one's own:
a list of known remaining problems handed to the author is unfinished work.

**Rewrite, do not patch.** A unit that every reader sees (the abstract, a
paragraph of the introduction, a caption) is edited as a whole. When a
change touches it, or a second local fix lands in it, write its chain again
and rewrite the unit from the chain; a unit patched sentence by sentence
keeps each sentence correct and loses the logic between them. A layout fix
never changes the wording of such a unit by adding words: it changes a
sentence elsewhere, or says something more.

**How much to check after a change.** A check is repeated only over what the
change could have affected. After a local edit: rebuild, run the layout and
figure scripts, and reread the edited passage with every place that states
the same claim or term. After a new or changed sentence about a cited work:
check that sentence against the work. `scripts/check_claims.py` lists
exactly those sentences: it keeps a ledger of the citing sentences already
checked, keyed by their text, so an unchanged sentence is not checked twice.
The full independent review is for a first complete draft and for a
structural revision, one that changes the central idea or reorders the
argument. It is not rerun after wording, consistency or layout fixes, nor
after a claim is restated, a paragraph is cut or a sentence is moved: for
those, reread every place that states the same claim and stop. When unsure
whether a change is structural, it is not. Findings are closed in one pass:
everything the writer can settle is settled before reporting, and only a
choice that belongs to the author is brought to the author.

**When a reader struggles, look here.**

| What the reader does | Where the fault is |
| --- | --- |
| Cannot give a one-sentence summary | the idea, the title (section 1, 2) |
| Asks why something matters | a missing context or gap (section 1, 3) |
| Asks "so what?" | a missing takeaway (section 1, 4) |
| Shows little interest | the gap in the introduction (section 3) |
| Does not agree with the conclusion | the evidence and its link to the claim (section 4, 7) |
| Remembers items but not what they add up to | a list where a synthesis belongs (section 1) |
| Stumbles on one passage | paragraphs and sentences (section 6) |
| Is left with unanswered objections | the conclusion and the scope of the claim (section 4) |

The checklist follows. Read the whole paper once per group; every item
should hold.

**Projection**
- The projection table is filled: every slot appears in the abstract, the
  introduction and the body, in the same terms and order.
- Every grouping the paper uses (gaps, parts, factors, stages, failure
  types, responsible components) is mapped onto the others in one stated place and in the
  overview figure; no term that carries the map is used before it is
  defined; no two groupings split what is one thing.
- The central idea fits in one sentence that is a principle, not a
  conjunction of findings: every finding follows from it; the title,
  abstract, introduction, contributions, section titles and conclusion say
  the same.
- Every claim in the abstract and introduction points to a section and a
  number, and is no stronger than they are.
- Every hook has its payoff and every payoff its setup; the conclusion
  answers the opening.
- Write out the chain of the abstract, one clause per sentence, and the
  chain of the introduction, one clause per sentence. In each, every
  sentence starts from what the previous one ended on; a sentence that does
  not is reported. The two chains run in the same order.
- Every detail in the abstract is one its chain needs; every name it gives
  it uses again.
- What the paper proposes is written as a proposal and not as a fact the
  field accepts; every principle stated in the abstract or introduction is
  argued in the body.
- List the claims of the abstract and the introduction and mark the basis of
  each: a citation for a claim about the world outside the paper, a section
  where the body argues it for a claim of the paper's own (the text need not
  point to it). A claim with neither is reported.
- Every example states only what is true of the thing it describes: check it
  against how that thing actually behaves, not against the point it serves.
- Every group of items in the paper (gaps, design parts, findings,
  analyses, guidance, related work, appendix sections) is organized by a
  named model that explains it, and what follows is derived from that model.
  For each group, write down its organizing structure in one sentence; a
  group whose structure is "the order we found them" or "one tip per
  finding" fails. The figures and tables of the main text and the appendix
  are one such group: list them all with the question each answers, merge
  those that answer the same question, and order them by the paper's model.

**Layers**
- The story file exists and matches the paper: the one sentence, the title,
  the chain, and each step's place in the abstract, the introduction, the
  body and the appendix.
- Each layer holds only what the table in section 1 allows it: no symbol,
  parameter name, mechanism name or coined term in the abstract; no symbol,
  equation or unexplained name in the introduction.
  `scripts/check_layers.py` reports the mechanical part.
- Every section that defines something runs from an example to the
  intuition, the definition, the property as an equation and the
  parameters, and does not open on a formalism.
- The kind of contribution is clear by the end of the first page.
- The abstract has at most two numbers and about 150 to 200 words; each
  contribution is one sentence.
- Every optional section has a reason no required part covers.
- The introduction states the problem before any term the paper coins, and its
  last gap is the one the paper closes.
- Section openings alone read as the argument; every module has a motivation
  and a place in the evidence.
- The title and the central idea hold for every subject the paper reports, or say for
  which; each causal word ("causes", "shapes", "fixes") rests on an
  intervention.
- Settable properties are described as settable; every unusual setting is
  stated with its reason, in the main text or the appendix.
- Every appendix item is reached from the main text.

**As a skeptical reviewer**
- What does the reader learn that they did not know?
- Is the targeted failure real and not trivial, and the gain not predictable?
- Are the strongest baselines there, under a fair protocol, with standard
  metrics, on data hard enough to prove the point?
- Does every key design have an ablation?
- Is the setting realistic, the method free of per-scenario tuning, and its
  benefit larger than the complexity it adds?
- Could a knowledgeable reader reproduce it from the paper and appendix?

**Paragraphs, sentences, terms**
- Paragraph openings alone read as the argument; each is a claim, not a
  procedure.
- One term per concept; recurring lists in one order in text, equations,
  tables and figures; one notation. List every concept with its variants and
  keep one.
- Every abbreviation, short name and coined word that appears is defined
  where it first appears; the remedy for an undefined name in the abstract
  is usually to remove the name, not to add its definition.
- Parentheses only define or cite.
- Read the abstract and introduction one sentence at a time: each has a
  nameable job, answers the question the previous one raised, and implies
  nothing the paper does not mean. Then the same for the first and last
  sentence of every paragraph in the body.
- Every pronoun has one clear referent, and no compressed phrase leaves out
  who acts or on what: for each, write the expanded sentence and check that
  the text says it.
- No part is named by a consequence; parts that are not parallel are not
  listed as parallel; the words inside every figure match the text.

**Tone and traces**
- No hedges, defenses, unrequested caveats, promises or non-existent
  problems; no result stated by what did not happen, no experiment defined by
  what it is not.
- No development history, no account of how the idea was reached, no
  needless internal term: list every name that comes from the code or the
  team; each is a concept the paper introduces, a cited model's term or a
  name in the released code, is defined at first use, and is used more than
  once.

**Numbers and references**
- Every number matches its single source; every cross-reference resolves.
- `scripts/check_citations.py` reports nothing: every reference exists and
  matches its record, preprints with a published version cite that version,
  and no key is cited without an entry.
- Every sentence that says what a cited work does or finds has been checked
  against that work, not against memory.

**Figures and tables**
- Every page has been rendered to an image and looked at after the last
  change, appendix included: compile warnings and text checks do not show a
  clipped title, a table of ragged two-line rows, a float far from its
  text, or a half-empty page. A change to a figure or table is not done
  until its page has been seen.
- A figure or panel carries more than a sentence could: two or three
  numbers are stated in the text or a table, not drawn as bars.
- Each caption says first what the figure or table is, then how to read it,
  then its conclusion; a comparison table uses marks, not phrases, in its
  cells.
- Each has a purpose and states its conclusion; all share one style and agree
  with the text; the text interpreting each is on the same page.
- `scripts/check_figures.py` reports nothing.

**Layout**
- Figure 1 is on the first page, and every float is on the page of its first
  mention or the next: check both after any edit that changes the length of
  the first pages.
- `scripts/check_layout.py` reports nothing: no short last lines (captions
  and the abstract included), no empty
  column bottoms, main text within the limit. Fix each line by rewording with
  real content, never filler; fix each gap by moving floats or tightening
  text.
- The page budget is used in full.
- Every build of the paper (anonymous and named) passes the layout check,
  on PDFs built with the engine the readers' copy is built with.
- Each float sits on the page of its first mention or the next.
- The template is untouched. The test is scope: a setting that applies to
  every page or to every element of a kind (text width, margins, line
  spacing, font size, spacing around all floats or all lists, the style of
  all footnotes or captions, a redefined template command) is a template
  change, whether it sits in the preamble or in a section file. A setting
  written on one element (the spacing of one list, the size of one table,
  the placement of one figure) is not. Venues reject papers for the first
  kind.
- No overfull lines; footnotes and captions follow the template's style; the
  appendix starts on a new page.

## 12. Scripts

Each prints one line per problem and exits non-zero if any is found. Run them
with `uv run scripts/NAME.py ...`; the two that read the compiled PDF declare
their one dependency (PyMuPDF) inline, and the others need only the standard
library.

- `scripts/check_layout.py paper.pdf [--end-marker HEADING] [--page-limit N]`:
  short last lines (narrower than half the column) in body paragraphs,
  captions and the abstract, empty space at column
  bottoms on main-text pages, and whether the main text ends within the
  limit. Body size and one- or two-column layout are detected.
- `scripts/check_figures.py paper.pdf`: low-resolution raster images,
  inline rasters to review, fonts not embedded or Type 3.
- `scripts/check_citations.py refs.bib --tex main.tex sections/`: references
  no database or URL can confirm (possible hallucinations), title, first
  author or year disagreeing with the record, identifiers resolving to another
  work, arXiv entries with a published version, dead URLs, duplicates, and
  cited keys missing from the .bib. It queries Crossref, arXiv, Semantic
  Scholar and Open Library with the .bib's own titles and identifiers, and
  skips a service that answers with a rate limit or bot check. It cannot judge
  whether a work says what the paper attributes to it.
- `scripts/check_claims.py LEDGER.json FILE.tex ...`: the sentences that cite
  a work and are not yet recorded as checked against it. A reader checks each
  listed sentence against the work and records the result with `--record ID
  --verdict supported --evidence "..."`; a sentence whose text changes is
  listed again, an unchanged one is not. The ledger is kept with the paper.
- `scripts/check_layers.py ABSTRACT.tex INTRODUCTION.tex [--max-words 200]`:
  the form of the top layers, as the table in section 1 sets it. Whether a
  layer sits at the right level of abstraction is judged by the layered
  reading in section 11.

## Sources of the model

The layered, self-similar structure follows Mensh and Kording, "Ten simple
rules for structuring papers" (2017); the three moves of the introduction
follow Swales' Create a Research Space model (1990); the broad-narrow-broad
sequence is the hourglass model of the research article; the expectations
for sentences follow Gopen and Swan, "The Science of Scientific Writing"
(1990); the rules on contributions, intuition and readers follow Peyton
Jones, "How to write a great research paper"; the requirement that the end
answer the beginning follows Schimel, "Writing Science" (2012).
