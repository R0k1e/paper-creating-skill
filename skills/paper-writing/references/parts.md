# Parts of the paper

How to write each part, once the reader, the idea and the story table are
settled (`SKILL.md`, sections 2 to 4). What each part is for, and the test it
must pass, is in section 7 there.

## Space

Space tells the reader what matters. Divide the pages before writing, by the
chain: the links that are new or will be doubted get the most, what the reader
already accepts gets the least.

What is usual, from 56 long papers drawn at random from ACL 2025 (published
versions, main text about 8.5 pages; middle half in brackets; figures and
tables count to the section they stand in):

| Part | Pages | Share |
| --- | --- | --- |
| Introduction, with Figure 1 | 1.3 (1.1-1.5) | 15% |
| Related work | 0.7 (0.5-0.9) | 8% |
| Problem, method or data | 2.5 (2.0-3.3) | 29% |
| Experiments and results | 3.4 (2.5-4.0) | 40% |
| Discussion, where there is one | 0.7 (0.4-1.0) | 8% |
| Conclusion | 0.2 (0.2-0.3) | 2% |
| Figures and tables, together | 9 (8-10) | |

`scripts/measure_sections.py` measures a paper, or a set of papers.

These are a check, not a target. A method paper moves space to the method, an
analysis to the results. For another venue, measure a few of its recent papers
of the same kind. A part far outside the range has a reason, or is telling the
reader the wrong thing:
- a setup longer than the results says that the work is the instrument;
- a long introduction usually holds definitions or results that belong below;
- a main claim with less room than a side finding has been misplaced.

**By page.** A reader turns the pages before reading them.
- Page 1 holds the title, the abstract, Figure 1 and the problem.
- The contribution is on page 2 at the latest, and the first result by the
  middle of the paper.
- Each page has one point that a reader who only turns the pages would take
  away, usually carried by its figure or table. Two pages in a row of text
  alone, or two large tables side by side, are a sign to redistribute.

**Care is not divided like space.** The parts most readers see, and those on
which a reviewer decides, are read word by word, however short; the parts in
which things are looked up need to be correct and easy to search.

| Care | Parts | What it means |
| --- | --- | --- |
| **Every word** | title; abstract; first paragraph; the sentences that state the problem and the contribution; Figure 1; every caption's bold title; the sentence that states each main result; the description of the closest work | each word is weighed: what it claims, what it leaves out, how else it can be read. Cold reads until nobody stumbles |
| **Every sentence** | the rest of the introduction; definitions; what was compared and how it was scored; the argument around each main result; limitations; conclusion | each sentence is needed, follows from the last and is no stronger than its evidence |
| **Every fact** | the rest of the setup; side findings; the body of related work; appendix | numbers, names, prompts and citations are right and complete; plain wording is enough |

The first and last sentence of a paragraph, and the first of a section, move up
one row: a reader who skims reads these.

**What can shrink.** Setup detail that no doubt depends on (versions,
settings, full lists); side findings, to a sentence and an appendix; a number
the table already shows; works in related work that serve neither end of their
paragraph; a discussion that repeats the results. **What cannot:** the problem
and why it is open; the definition a result rests on; how far the measure can
be trusted; the comparison that decides a main claim; a cost or an exception
that changes it.

**When it is too long**, cut in this order: what serves no link; what is said
twice; detail that belongs in the appendix; side findings. The evidence for the
main claims goes last, and the template is never squeezed.

## Title

It is the one part every reader sees, and most see nothing else. It gives the
central idea to someone who knows nothing of the paper.

1. **Choose what it says.** Take the one sentence and ask which part of it a
   reader would repeat to a colleague. The explanation, the method and the
   exceptions stay for the abstract unless one of them is the contribution.
2. **Choose the form.** Look at how recent papers of the same kind in the venue
   are titled, and depart from that only for a reason.
   - *What was done* ("Measuring the gap between X and Y in Z", "NAME:
     evaluating X in Y") is the common form and the safe one: it carries the
     setting and the object, and stays true when the result has exceptions.
     The object is specific enough to hint at the finding.
   - *What was found* ("Xs do Y when Z") is stronger, and fits only when the
     finding is one plain sentence that holds nearly without exception.
   - *The topic alone* ("X in Y") fits when X is itself the news.
   - A *name* in front says that the paper is about the artifact. Leave it out
     when the paper is about a phenomenon.
3. **Write several**, each stressing a different part (the finding, the cause,
   the consequence, the question), and compare them on the tests below. Do not
   polish the first one.
4. **Cut.** The main point comes first and no word is there for form ("a study
   of", "towards", "on the"). Eight to twelve words is usual.

It passes when:
- a cold reader, given the title alone, says what the paper is about and what
  was done or found, and does not take it for something obvious or for another
  paper;
- it uses no term the paper coins, except a name whose ordinary meaning helps;
- it names what the paper is about in the words people search for;
- it claims no more than holds across the evidence, and would survive a change
  in the results that are still open;
- no published paper has the same title or one easily confused with it: search
  before settling.

Most titles have two parts: something short to remember, then what was done
or found. In front stands a system's name, or, for an analysis, a few plain
words that already carry the question or the finding ("Who checks the checker?
Evaluating ..."). The second part can stand alone. Avoid the worn "X is
not Y" and "X is all you need". A quotation, a pun or an
allusion that needs its source to be understood only delays the point. A
slogan that would fit any paper in the field says nothing.

Draft it early and return to it: a title that no longer fits shows that the
story has moved.

## Abstract

A complete story on its own: the field narrowed to the open question, with why
it matters; what this paper does, named by its technique and not its details;
the findings, which answer the question it opened with.

- **One chain.** Before writing, list its links, one clause each, so that each
  starts from what the previous one ended on (the setting; what is missing in
  it; what we propose; why that is possible; what we built; what it achieves).
  One sentence per link. A sentence that is not a link belongs in the
  introduction. The usual failure is giving results before the reader can
  understand them.
- **The lowest layer that needs it.** A detail (the name of a part, an
  analogy, a dataset or model, a second number) enters only if the chain
  breaks without it. A part is named only if the abstract uses the name again.
  The craft is in naming each technique so that the reader never feels a jump.
- **Whose claim it is.** What the paper proposes is written as a proposal (we
  propose, we argue); the indicative is kept for what the field accepts and
  what the paper measures. A proposal written as a fact reads as common
  knowledge, and the contribution disappears. Never supply a general principle
  to make a framing sound complete: every principle stated in the abstract or
  introduction is one the body argues.
- **Size.** About six sentences and 150 to 200 words, within the venue's
  limit; each contribution one sentence: what it is and what it gives. At most
  one or two numbers, each carrying a finding; counts of runs, items or splits
  belong in the body.
- **The end.** It may end on the findings. A closing sentence stays only if it
  says in plain words what they imply for the reader. The one sentence is
  never appended as a slogan, here or anywhere else, and a line that sounds
  like a motto ("X is not Y.") without being derived from the sentence before
  it is cut.

The abstract and the introduction are read as wholes, and wholeness comes
first. When a local demand (a definition, a caveat, a reviewer's point, a line
of layout) conflicts with the chain of either, the chain wins and the demand
is met in a lower layer.

## Introduction

Think backward, then write forward: first answer which problem is unsolved and
why, what the contribution is, why it works at root and what insight it
brings; then write from what the reader knows toward that answer. It follows
the abstract's chain in the same order, each link grown into a paragraph, and
answers the reader's four questions in their order. Its own chain is worked
out sentence by sentence before it is written: what each takes from the one
before and hands to the one after.

**Scope.** The first sentence connects what the reader already knows to the
paper's setting. It often needs a half clause on the development that brought
the setting about ("As X grows able to do Y, people use it for Z"). The clause
earns its place by reaching the setting in the same sentence. A development
stated for its own sake ("Recently, X has achieved great success") leads
nowhere, and an opening that starts inside the setting leaves the reader
asking which X is meant. The rest of the paragraph gives what the field
accepts, with citations (what these systems now do), and says outright what
the paper studies and, where a reader would assume more, what it does not.

**Motivation.** Say in plain terms, before any term the paper coins, what goes
wrong, for whom and what it costs, with a sign that it happens in reality.
Then introduce the notion the paper turns on, in general terms first. An
example illustrates that notion; it never opens the introduction and never
stands in for the general statement. A striking one is not understood before
the scope is, and usually belongs with the problem. This is not a literature
review.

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

**Contribution.** State the idea, what was done and the principal findings, as
the answer to the problem. Give the novel part the most space.
- Write the contributions first of all: they drive the paper, and the body
  exists to substantiate them. Each is a claim that could be refuted, in one
  sentence with at most one number, pointing to the section that supports it.
  Enumerate them when they are naturally separate; never pad to a count or
  split one derivation into items.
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

## Body

Each section is the story in small: it opens by saying why it follows from the
last and what it will establish, gives the support, and closes on what has
been shown. Titles of sections and results state what they establish; a
figure's title says what it is (`figures.md`, Captions).

**From the example to the formalism.** A section that defines something builds
it in steps: a concrete example; the intuition it shows; the formal
definition; the property the paper relies on; the parameters that set it. It
never opens on a tuple or an equation, and the same example is carried
through, so the reader maps each symbol to something already seen.

**The order of justification, not of discovery.** How the idea was reached is
not how it is argued. Take the most direct route a reader can verify: the
problem, why it is hard, the principle that resolves it, the design that
follows, the evidence. A discarded approach appears only if it is a baseline
the reader would otherwise propose, stated as an alternative and why it fails.
What motivates the design is a property of the problem the reader can check,
not the moment it was noticed.

## Problem definition

It states the scope: the settings, data and assumptions the claim covers.

## Method

Before writing, answer for each module how it runs, why it is needed and why
it works.
- **Derive, don't list.** Ground the problem in a field or principle that
  already solved its analogue, and derive the design from it.
- **Intuition first.** A reader who has it can follow the details, and one who
  skips the details still keeps something: an example, then the general case.
- The overview paragraph says what is given and what is produced, the core
  contribution, where the overview figure is and what each subsection covers.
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

## Experiments

How to get from a claim to the evidence for it, choose the setting and write
the section is in `references/experiments.md`.

## Related work

It protects the story. At each link of the chain a knowledgeable reader asks
"has this not been done?", and one paragraph answers: how far others have come,
and where this paper goes on from there. The topics come out of the story, not
out of the literature.

1. **Choose the topics from the chain.** For each link write down the
   objection "this is already known from ..."; the works it names are the
   topic. Two to four result. A topic that guards no link is cut, and so is a
   work that serves neither the first nor the last sentence of its paragraph.
2. **Order them as the chain runs**, not by year or by size.
3. **Build each paragraph from its two ends.** The first sentence says what
   others have established; the last says what they leave open that this paper
   takes up. Between them the works are grouped by approach and joined into
   one statement, not listed one by one.
4. **Give the closest one or two works their own sentences**: what is shared,
   what they do not answer, what this paper adds. Say it so that their authors
   would agree. Do not hide the strongest one.
5. **Say where earlier results agree.** A finding that confirms or explains
   ours supports it; not every work has to be a contrast.

The introduction uses prior work only to show that the problem is open, in a
sentence or two; the detail is here, and both say the same of the same work.
A difference counts only if it matters to the problem: another dataset or a
newer model is not one. Use technical, not promotional, language, and explain
what is gained rather than listing every flaw. Unless the venue's convention
says otherwise, the section comes after the idea: before it, the reader cannot
follow a compressed comparison.

## Conclusion

The problem, the idea, the strongest evidence and what it changes: how the
problem was solved and what that says about the larger problem the paper
opened with. It may close with a short outlook, stated as a direction, not as
a promise of work or an admission of what is missing.

## Limitations

They state where the contribution applies: what it is built for, what it
assumes and what it does not handle, judged against what the paper claims to
be. A property the paper never claims is not a limitation to list. They are
not an inventory of the study's size, such as how many models, datasets or
runs it used, which the experiments already report, and not a list of its
defects.

## Optional sections

A section the venue does not require (an ethics statement, a broader-impact
note, an acknowledgement of tools) appears only when it says something the
reader needs that no required part says.

## Appendix

The main text argues; the appendix completes. Detail that supports but does
not advance the argument belongs here, where completeness matters more than
polish.
- Every item is reached from a claim in the main text, and nothing the
  argument depends on lives only here.
- A knowledgeable reader can reproduce the work from the paper and the
  appendix.
- Every design choice a reader would not assume (a component
  left out, a restricted input, an unusual default) is stated as a setting, with what it is
  for, in one sentence. The appendix is enough for a setting the argument does
  not rest on; unexplained, it reads as an oversight.

## By kind of paper

**Analysis paper (benchmark, environment, measurement framework).** Its
contributions are usually the instrument, the evaluation and what it finds,
and the experiments that explain the findings. The abstract says what is built
and what makes it controllable, what is evaluated, the phenomena found and
what follows. Define the task formally, with symbols, and state as an equation
the property that makes it hard. Name every parameter that scales or
controls it and the value this paper uses. Show what the benchmark contains,
such as the distribution of task types, inputs or difficulty, in a figure in
the body or the appendix. Give each chosen distribution its reason (a standard
model, a property it guarantees) and each parameter value its source, stated
as a fact the reader can check, never an invented history of how it was
picked.
