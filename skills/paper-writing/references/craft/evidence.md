# Evidence: claims, numbers, references

## Strength

- State each claim at exactly the strength its evidence allows. Organize the
  exposition so that each part maps to the evidence that supports it.
- Keep causal and correlational evidence apart (`thinking/results.md`): an
  intervention shows a cause only for the subjects it ran on. The title and the
  central idea claim only what holds across the evidence; an explanation
  supported by one subject or one intervention is offered as an explanation,
  not stated as the finding.

## Basis

- A claim about the world outside the paper (what a field does, how other
  systems work, what is known) rests on a citation.
- A claim of the paper's own rests on its argument or its evidence. In the
  introduction the contribution list says where each is argued; the prose does
  not also carry section pointers.
- A citation is attached to the one statement it supports, in the introduction
  above all, not gathered at the end of a sentence to show coverage.
- A way of describing others' work that the paper introduces (a distinction, a
  model of prior systems, a term for what they share) is the paper's own claim:
  it is presented as the paper's description and argued, not asserted as a fact
  about the field.
- What prior systems or benchmarks do or lack is argued with evidence a reader
  can check, such as a comparison stated property by property, each entry read
  from the work. Citing the works being characterized is not that evidence.
- An example states only what is true of the thing it describes: check it
  against how that thing actually behaves, not against the point it serves.

## Numbers

Every number traces to one source of truth, and every derived artifact copies
it. When a number is wrong, fix how it is produced, not only where it appears.
Every cross-reference resolves.

## Every sentence rests on something

Each sentence of the finished paper, headings and captions included, is of one kind and
has its basis: a result rests on a command that prints it, on a file or on a table; what
was done rests on the code or data that shows it; what another work says, on a place in
that work; an argument, on what it follows from. A number typed by hand, or a quantity in
words ("half", "three of four"), needs a command that computes it from the data.

`scripts/check_claims.py LEDGER.json FILE.tex ... --numbers numbers.tex` keeps the record
and fails while any sentence is unchecked, unsupported, or no longer true: it runs the
commands and lists a sentence again once its words or its numbers change. The script makes
sure that none is skipped. Whether the basis bears the sentence is judged by fresh agents:
- `--list K/N` gives each its share. They get the sentences, the data and the code, not the
  writer's reasons, and look for what is wrong: a right number under the wrong words
  (which systems, which cases, percent of what), "most" and "every" that do not hold, a
  described procedure that is not the one run, two places that disagree.
- They write records; `--merge` takes them over. For a sentence that fails, ask first
  whether a reader misses it if it is cut; only then is it corrected or made weaker.
  Never change the record instead. The changed sentence is checked anew.
- The citing sentences go to one that opens the cited works.

## References

Every reference is a real work whose authors, title, year and venue match its
record, cited in its published version when one exists, and every claim
attributed to it is one the work actually makes, checked against the work and
not against memory. A reference that cannot be found is removed, never guessed
at.

- Everything used that others made is cited where the setup names it: models,
  baselines, datasets, benchmarks, metrics, tools. A model without a paper is
  cited by its official system card, model card or report. A condition the
  authors wrote themselves is said to be theirs. The script cannot see a
  missing citation, so list what the setup names and tick each one off.
- `scripts/check_citations.py refs.bib --tex main.tex sections/`: references no
  database or URL can confirm (possible hallucinations), title, authors or year
  disagreeing with the record, identifiers resolving to another work, arXiv
  entries with a published version, dead URLs, duplicates, and cited keys
  missing from the .bib. Author lists are held to the version cited: the
  published one if the entry names a venue, since lists change after the
  preprint. Give such an entry the URL of its page at the venue, which then
  decides. It queries Crossref, arXiv, Semantic Scholar, DBLP, OpenReview and
  Open Library with the .bib's own titles and identifiers, and skips a service
  that answers with a rate limit or bot check. An entry that no service
  confirms, or whose authors it could not compare, fails until it is compared
  by hand and named with its source (`--by-hand`). It cannot judge whether a
  work says what the paper attributes to it.
