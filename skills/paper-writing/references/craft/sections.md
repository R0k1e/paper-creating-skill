# Parts of the paper

How to write each part, once the reader, the idea and the story table are
settled (`SKILL.md`, "Reader" to "Story"). The parts stand in the order in
which readers reach them, the five stops of `SKILL.md`. For each stop: what a
person and an agent come for, then how to write its parts. A part whose purpose
cannot be named is removed.

**What each part may hold.** Resolution is set by vocabulary as much as by
length.

| Part | Holds | Does not hold |
| --- | --- | --- |
| Abstract | the field, the question, the system by name, the phenomena found, what follows; one or two numbers | symbols, parameter names, names of mechanisms or parts, terms the paper coins (except its one handle, explained in the same sentence), how an experiment was run |
| Introduction | the terms the paper coins, each first said in plain words; the numbers that carry a finding | symbols, equations, an abbreviation or part named and not explained |
| Body | the formal definitions, symbols, parameters and all the evidence | anything the parts before did not prepare |

## Stop 1: found

A person scans a list of titles; an agent sends a query and gets titles and
abstracts back. It works when either can guess the idea and knows whether it
concerns them.

### Title

It is the one part every reader sees, and most see nothing else. It gives the
central idea to someone who knows nothing of the paper.

1. **Choose what it says.** Take the one sentence and ask which part of it a
   reader would repeat to a colleague. The explanation, the method and the
   exceptions stay for the abstract unless one of them is the contribution.
2. **Look at the neighbours.** The title will stand in a list beside them. Take the
   titles of the closest papers in the research record, and search arXiv and the
   venue for each word you mean to use and for the problem in plain words. Note
   - *the field's words* for the subject, the object and the problem. One or two of
     them stand in the title, so that who knows the neighbours finds this one;
   - *the forms in use*, and which are worn: a pattern that a dozen recent titles
     share no longer sets anything apart;
   - *what a word means here*. A plain word may be another topic's term, and
     then a search for it returns that topic: the words beside it must make
     clear which is meant;
   - *what no neighbour says*. That is the paper's own part of the title.
3. **Choose the form.** Look at how recent papers of the same kind in the venue
   are titled, and depart from that only for a reason.
   - *What was done* ("Measuring the gap between X and Y in Z", "NAME:
     evaluating X in Y") is the common form and the safe one: it carries the
     setting and the object, and stays true when the result has exceptions. The
     object is specific enough to hint at the finding.
   - *What was found* ("Xs do Y when Z") is stronger, and fits only when the
     finding is one plain sentence that holds nearly without exception.
   - *The topic alone* ("X in Y") fits when X is itself the news.
   - A *name* in front says that the paper is about the artifact. Leave it out
     when the paper is about a phenomenon.
4. **Write several**, each stressing a different part (the finding, the cause,
   the consequence, the question), and compare them on the tests below. Do not
   polish the first one.
5. **Test them in the list.** Put each candidate, shuffled, among fifteen neighbours, and
   ask fresh readers who only have the problem which three they would open; vary
   the wording of the problem, and ask at least eight times a candidate, since
   a few answers mislead. Ask others what they expect from the title alone. If
   the candidates do equally well, keep the one that is easier to retell.
6. **Cut.** The main point comes first and no word is there for form ("a study
   of", "towards", "on the"). Eight to twelve words is usual.

It passes when:
- a cold reader, given the title alone, says what the paper is about and what
  was done or found, and does not take it for something obvious or for another
  paper;
- it uses no term the paper coins, except a name whose ordinary meaning helps;
- it names what the paper is about in the words people search for
  (`thinking/telling.md`, "Found by words");
- it claims no more than holds across the evidence, and would survive a change
  in the results that are still open;
- no published paper has the same title or one easily confused with it: search
  before settling.

Most titles have two parts: something short to remember, then what was done or
found. In front stands a system's name, or, for an analysis, a few plain words
that already carry the question or the finding ("Who checks the checker?
Evaluating ..."). The second part can stand alone. Avoid the worn "X is not Y"
and "X is all you need". A quotation, a pun or an allusion that needs its
source to be understood only delays the point. A slogan that would fit any
paper in the field says nothing.

Draft it early and return to it: a title that no longer fits shows that the
story has moved.

## Stop 2: the first glance

A person looks at Figure 1, Figure 2 and the main table for a few seconds each,
with nothing read but the title. An agent has their captions, heads and labels,
as text. It works when, from these alone, a stranger says what goes wrong or
gets better, what was done, and what came out, and wants to go on.

How to design the three is in `thinking/figures.md`. Two things are asked of
them together:
- **They are easy on the eye.** Each makes one point and has room around it. A
  figure into which everything was put is skipped at this stop, however right.
- **They speak one language**, and their words are explained on them or in
  their captions, since no text has been read yet.

## Stop 3: worth reading?

A person now reads the abstract and the introduction to see whether the first
impression holds. An agent asked "is this worth my time?" reads about as far.
It works when both can retell the paper, name its main number and what it is a
share of, say what to do with it, and say how far it holds.

### Abstract

A complete story on its own: the field narrowed to the open question, with why
it matters; what this paper does, named by its technique and not its details;
the findings, which answer the question it opened with.

- **One chain.** Before writing, list its links, one clause each, so that each
  starts from what the previous one ended on (the setting; what is missing in
  it; what we propose; why that is possible; what we built; what it achieves).
  One sentence per link. A sentence that is not a link belongs in the
  introduction. The usual failure is giving results before the reader can
  understand them.
- **As late as possible.** A detail (the name of a part, an analogy, a dataset
  or model, a second number) enters only if the chain breaks without it. A part
  is named only if the abstract uses the name again. The craft is in naming
  each technique so that the reader never feels a jump.
- **Whose claim it is.** What the paper proposes is written as a proposal (we
  propose, we argue); the indicative is kept for what the field accepts and
  what the paper measures. A proposal written as a fact reads as common
  knowledge, and the contribution disappears. Never supply a general principle
  to make a framing sound complete: every principle stated in the abstract or
  introduction is one the body argues.
- **Size.** About six sentences and 150 to 200 words, within the venue's limit;
  each contribution one sentence: what it is and what it gives. Each number
  carries a finding; counts of runs, items or splits belong in the body.
- **The end.** It may end on the findings. A closing sentence stays only if it
  says in plain words what they imply for the reader. The one sentence is never
  appended as a slogan, here or anywhere else, and a line that sounds like a
  motto ("X is not Y.") without being derived from the sentence before it is
  cut.

The abstract and the introduction are read as wholes, and wholeness comes
first. When a local demand (a definition, a caveat, a reviewer's point, a line
of layout) conflicts with the chain of either, the chain wins and the demand is
met in a later part.

### Introduction

Think backward, then write forward: first answer which problem is unsolved and
why, what the contribution is, why it works at root and what insight it brings;
then write from what the reader knows toward that answer. It follows the
abstract's chain in the same order, each link grown into a paragraph, and
answers the reader's four questions in their order. Its own chain is worked out
sentence by sentence before it is written: what each takes from the one before
and hands to the one after.

**What the introduction tells.** Someone who stops at the end of it, a person
or an agent that read three pages, can retell the paper and use it. Check that
each of these is there, in about this order, and can be found at a glance:

| | The reader learns | Usual fault |
| --- | --- | --- |
| 1 | the setting: which systems, doing what, for whom | the field in general |
| 2 | why it matters, with one sign that it really happens and its number | the sign buried in a paragraph on something else |
| 3 | the problem or phenomenon itself, on one case, with its name | reached only after a page of theory |
| 4 | why it is still open: what existing work does and cannot do | a list of works |
| 5 | what was done, and outright what is new in it | the new part left for the reader to infer |
| 6 | what was found: each finding with one number and its section | findings without the size, or five numbers each |
| 7 | what to do with it and how far it holds, in two or three plain sentences | first said in the discussion; a prompt, command or recipe quoted here instead of beside its test |

A definition or a theory that only the body uses waits for the body; the
introduction keeps the half sentence it needs. The four questions below cover
these: scope 1; motivation 2 and 3; problem 4; contribution 5 to 7.

**Scope.** The first sentence connects what the reader already knows to the
paper's setting. It often needs a half clause on the development that brought
the setting about ("As X grows able to do Y, people use it for Z"). The clause
earns its place by reaching the setting in the same sentence. A development
stated for its own sake ("Recently, X has achieved great success") leads
nowhere, and an opening that starts inside the setting leaves the reader asking
which X is meant. The rest of the paragraph gives what the field accepts, with
citations (what these systems now do), and says outright what the paper studies
and, where a reader would assume more, what it does not.

**Motivation.** Say in plain terms, before any term the paper coins, what goes
wrong, for whom and what it costs, with a sign that it happens in reality. Then
introduce the notion the paper turns on, in general terms first. An example
illustrates that notion; it never opens the introduction and never stands in
for the general statement. A striking one is not understood before the scope
is, and usually belongs with the problem. This is not a literature review.

**Problem.** Narrow paragraph by paragraph: what is known, then the critical
unknown. The last unknown is the one this paper removes, and it sets what the
reader expects the paper to deliver; deliver exactly that.
- A problem is a limitation plus its technical reason. Discuss prior work only
  around the one the paper solves, and say for each what fails and why.
- State each shortcoming as its own sentence: what is lacking and what cannot
  be done as a result. Several packed into one sentence, or named only as "the
  first, the second, the third", cannot be told apart.
- Credit what predecessors achieved before naming their shortcomings. Credit
  given to others takes none from the paper.

**With Figure 1.** The figure and the first two paragraphs are one piece of
work. The prose gives the general statement, the figure the case; the text
points to it where the thing that goes wrong is first named, and does not
describe it. The figure uses no word the introduction has not said by then, and
its case is the one the later sections return to.

**Contribution.** State the idea, what was done and the principal findings, as
the answer to the problem. Give the novel part the most space.
- Write the contributions first of all: they drive the paper, and the body
  exists to substantiate them. Each is a claim that could be refuted, in one
  sentence with at most one number, pointing to the section that supports it.
  Enumerate them when they are naturally separate; never pad to a count or
  split one derivation into items.
- After the list comes only what the reader should do with the findings and how
  far they hold. A new result, condition or exhibit there reads as a finding
  that missed the list: it joins the list or waits for its section.
- These pointers replace a paragraph that lists the sections.
- A finding is said in words the reader already has: every condition,
  comparison and percentage can be understood without the body.
- Do not present the method as a patch on a naive baseline; that reads as
  incremental and spends the reader's curiosity.
- Do not dress a simple pipeline in abstractions; explain the real mechanism.
  New names without mechanism create an illusion of novelty that reviewers
  punish.
- A claim the paper sets out to test is stated as a hypothesis, in positive
  form; the results say where it holds. It is not rewritten into the shape of
  the result.

## Stop 4: read

A person reads with doubts and looks for the answers. An agent reads through
and will quote single sentences. It works when each doubt meets its answer
next, and a sentence with a number still says of what, compared with what, when
it stands alone.

| Part | What it does | It works when the reader |
| --- | --- | --- |
| Problem definition | fixes what the claim covers | knows what is in and out of scope |
| Method, or how the study is built | makes the design read as inevitable | can say why each part is there |
| Setup | lets them trust the first result | knows what was compared with what, and how it was scored |
| Results | make the claims believable: the problem is real, the claim holds, for this reason, this far, and it was not known | can name, for each claim, the evidence and the doubt it answers |
| Discussion | says what it means | knows what to do differently |
| Related work | shows what is new | can say how this differs from the closest work |
| Conclusion | leaves the answer | can answer the question the paper opened with |
| Limitations | mark where the contribution applies | knows when to use it and when not |

A part that has a display is written around it: sketch the display first, then
write what it cannot say.

### Every section

Each section is the story in small: it opens by saying why it follows from the
last and what it will establish, gives the support, and closes on what has been
shown. Titles of sections and results state what they establish; a figure's
title says what it is (`drawing.md`, Captions).

**From the example to the formalism.** A section that defines something builds
it in steps: a concrete example; the intuition it shows; the formal definition;
the property the paper relies on; the parameters that set it. It never opens on
a tuple or an equation, and the same example is carried through, so the reader
maps each symbol to something already seen.

**The order of justification, not of discovery.** How the idea was reached is
not how it is argued. Take the most direct route a reader can verify: the
problem, why it is hard, the principle that resolves it, the design that
follows, the evidence. A discarded approach appears only if it is a baseline
the reader would otherwise propose, stated as an alternative and why it fails.
What motivates the design is a property of the problem the reader can check,
not the moment it was noticed.

### Problem definition

It states the scope: the settings, data and assumptions the claim covers. Its
definitions are shown on the case of Figure 1, so that it seldom needs a figure
of its own.

### Method

Before writing, answer for each module how it runs, why it is needed and why it
works.
- **Derive, don't list.** Ground the problem in a field or principle that
  already solved its analogue, and derive the design from it.
- **Intuition first.** A reader who has it can follow the details, and one who
  skips the details still keeps something: an example, then the general case.
- The overview paragraph says what is given and what is produced, the core
  contribution, and what each subsection covers. Figure 2 stands beside it, and
  the subsections follow the order of the figure and use its names. What the
  figure shows (which part feeds which) is not told again; the text says why it
  is so.
- After Figure 2 only the new part gets a display: a zoom if its idea can be
  seen, an algorithm if a reader has to rebuild it.
- A study without a method (a benchmark, an analysis) has the same section: how
  an instance is made, what varies, how it is scored. Figure 2 follows a few
  real instances through it; the full lists go to the appendix.
- Each module gets its design (input, steps, output), its motivation (a
  concrete failure without it, kept apart from implementation detail) and its
  technical advantage. Explain a component in the sentence that names it.
- Give the simplest design that works. Complexity added to look publishable
  makes the reader doubt that the method generalizes; the reader needs why and
  when something works, not how much work it took.
- Describe what the artifact can do, then what this paper chose and why. A
  length, budget or size that can be set is introduced as settable, followed by
  the value used; a chosen value is never presented as a property of the
  artifact.

### Experiments

How to get from a claim to its evidence, choose the setting, write each result
and turn numbers into insight is in `thinking/results.md`. The section is
planned as a sequence of displays (`thinking/figures.md`), the main table or
plot first, then one for each claim that has to be seen; each subsection is the
text around one of them, or has none. The main table opens the results, since
the reader has already seen it and wants it explained.

### Related work

It protects the story. At each link of the chain a knowledgeable reader asks
"has this not been done?", and one paragraph answers: how far others have come,
and where this paper goes on from there. The topics come out of the story, not
out of the literature.

1. **Choose the topics from the chain.** For each link write down the objection
   "this is already known from ..."; the works it names are the topic. Two to
   four result. A topic that guards no link is cut, and so is a work that
   serves neither the first nor the last sentence of its paragraph.
2. **Order them as the chain runs**, not by year or by size.
3. **Build each paragraph from its two ends.** The first sentence says what
   others have established; the last says what they leave open that this paper
   takes up. Between them the works are grouped by approach and joined into one
   statement, not listed one by one.
4. **Give the closest one or two works their own sentences**: what is shared,
   what they do not answer, what this paper adds. Say it so that their authors
   would agree. Do not hide the strongest one.
5. **Say where earlier results agree.** A finding that confirms or explains
   ours supports it; not every work has to be a contrast.

The introduction uses prior work only to show that the problem is open, in a
sentence or two; the detail is here, and both say the same of the same work. A
difference counts only if it matters to the problem: another dataset or a newer
model is not one. Use technical, not promotional, language, and explain what is
gained rather than listing every flaw. Unless the venue's convention says
otherwise, the section comes after the idea: before it, the reader cannot
follow a compressed comparison. A table is worth its space only when several
works differ on the same few properties and those are the ones the paper turns
on.

### Conclusion

The problem, the idea, the strongest evidence and what it changes: how the
problem was solved and what that says about the larger problem the paper opened
with. It may close with a short outlook, stated as a direction, not as a
promise of work or an admission of what is missing. It is not the abstract
again: what the abstract gave as a finding, the conclusion gives as what it
means for the reader's own work.

### Limitations

They state where the contribution applies: what it is built for, what it
assumes and what it does not handle, judged against what the paper claims to
be. A property the paper never claims is not a limitation to list. They are not
an inventory of the study's size, such as how many models, datasets or runs it
used, which the experiments already report, and not a list of its defects.

### Optional sections

A section the venue does not require (an ethics statement, a broader-impact
note, an acknowledgement of tools) appears only when it says something the
reader needs that no required part says.

## Stop 5: looked up

A person comes to the appendix for one thing, sent by a claim in the main text;
an agent searches it. It works when that thing is found at once and is
complete.

### Appendix

The main text argues; the appendix completes. Detail that supports but does not
advance the argument belongs here, where completeness matters more than polish.
- Every item is reached from a claim in the main text, and nothing the argument
  depends on lives only here.
- It is written, not filled. Each section opens with what it adds to which
  claim, and every table and figure has a few sentences that say what it shows
  beyond the main text. A table about which nothing can be said is cut or
  released with the data.
- **Pages of tables with no text** have one of three causes. The same runs are
  tabulated several ways: merge them into one table per question (one for the
  systems, one for the conditions with values and intervals together). Tables
  of an earlier state of the study were left in: cut them. The text that
  belongs to them stands elsewhere: give them a section of their own and put it
  beside them. Moving the floats comes last, since it only spreads the pile.
- A knowledgeable reader can reproduce the work from the paper and the
  appendix.
- Every design choice a reader would not assume (a component left out, a
  restricted input, an unusual default) is stated as a setting, with what it is
  for, in one sentence. The appendix is enough for a setting the argument does
  not rest on; unexplained, it reads as an oversight.

## By kind of paper

**Analysis paper (benchmark, environment, measurement framework).** Its
contributions are usually the instrument, the evaluation and what it finds, and
the experiments that explain the findings. The abstract says what is built and
what makes it controllable, what is evaluated, the phenomena found and what
follows. Define the task formally, with symbols, and state as an equation the
property that makes it hard. Name every parameter that scales or controls it
and the value this paper uses. Show what the benchmark contains, such as the
distribution of task types, inputs or difficulty, in a figure in the body or
the appendix. Give each chosen distribution its reason (a standard model, a
property it guarantees) and each parameter value its source, stated as a fact
the reader can check, never an invented history of how it was picked.
