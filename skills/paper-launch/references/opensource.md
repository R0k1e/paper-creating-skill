# Opening the source

Two people come to the repository. One has the problem and wants to use the
result today; the other doubts the paper and wants to see for themselves. Serve
the first on the first screen, the second below it.

## What to release

List everything the paper rests on, and settle each: released, described, or held
back with the reason.

| Kind | Release | Take care |
| --- | --- | --- |
| The thing to use: method, tool, prompt | always, on its own, without the experiments around it | works in a minute |
| Code of the experiments and analysis | what the paper uses | abandoned designs, old names and dead options go |
| Data made for the paper | with a card: what, how made, by whom labelled, known faults, licence | people in it; tasks that lose their worth once public |
| Outputs of models, scores | so that every number can be computed again without paying for the runs | terms of the providers; size; home folders and names in logs |
| Data of others | the script that fetches it, not a copy, unless its licence allows one | their licence and wish to be cited |
| Real sessions, private or company material | held back | nothing in the paper may need them to be believed without saying so |

## A clean repository

1. **Start new.** Copy what is released into a new repository with one commit. The
   old history holds drafts, names and sometimes keys, and deleting a file does
   not remove it from there. The working repository stays private.
2. **Look for what must not go out**: `scripts/check_release.py REPO --private
   words.txt`. The list holds names, project names, hosts and customers, and stays
   outside. The script knows forms, not meaning; for that, have a fresh agent read
   it (below).
3. **A key that was ever committed is replaced** at its provider, also if the
   repository was private.
4. **Names.** One name for each thing, that of the paper, in folders, options and
   figures. A reader of Section 4 finds the folder without a guide.
5. **Pin** the versions of packages, models and tools the numbers came from.
6. **Author and address of the commit** become public: set them on purpose.

## Licences

- Code: MIT or Apache-2.0 unless there is a reason; Apache adds a patent grant.
- Data and text: CC BY 4.0 is usual. State which files each licence covers.
- What was taken from others keeps its licence and notice; list it: icons, fonts,
  code, data. A copyleft part binds the whole.
- An employer or a university may own the work or have to clear it: ask early.

## It works for a stranger

Three depths, each with one command and what it should print:

| Depth | Needs | Shows |
| --- | --- | --- |
| Use it | nothing, or one install | the thing itself on one example |
| Compute the numbers again | the released outputs, a few minutes, no key | each table and figure |
| Run it all again | keys, machines | state the cost and the time, and that results of models vary |

Try the first two with `--try` in a fresh copy: it catches a missing file, package or
path that only your computer has. A missing key gives a sentence
that says what to set, not a stack of errors.

## Two fresh agents before it goes out

The script finds known forms and sees whether a command ends without an error. It
does not see a customer described without a name, nor a README that leaves out a
step. Make a copy with `--copy DIR` and give it to two agents that know nothing of
the project and get none of your conclusions. Each works on its own copy.

**Reads for leaks.** "This folder is about to be made public. Find whatever should
not be: real people, customers, companies, internal projects, hosts, accounts,
private conversations, text of others without a licence, notes to oneself. Read
README, code, comments and settings in full; of data and logs, some of every kind of
file, the largest and the oddest, and search for what you come across. Material may be
invented: say what makes you think it real. Give file, line and reason, never a key
itself, and say what you did not read."

**Uses it as a stranger.** "You found this repository today. Using only what is in
the folder, say in two sentences what it is; do what its README offers first; compute
the numbers again. Use a new environment and an empty home folder, no keys, and
nothing outside the folder but packages the README has you install; name every program and font you used that it does not
mention. Change no file to
make it work. Report each command, what it printed, whether that is what the README
says, and every place where you had to guess."

An empty home folder does not hide the programs and fonts of your computer: a missing
one is noticed only if the agent names what it used. Check each finding yourself, repair it in the repository, then ask new agents on a new
copy: the old ones already know the answer. A run that needs keys or costs money is
not tried by them; its command is checked up to the sentence that asks for the key.

## README

In this order; the first screen ends after 4.
1. Name and one sentence: what it shows or does, for whom.
2. One picture or the clip: the case, not the architecture.
3. The thing to use, ready to copy.
4. Links: paper, page, data.
5. The main result, a small table, with its limits.
6. Compute the numbers again; run it all again.
7. What is where: one line for each folder.
8. How to cite, licence, how to reach the author.

No row of badges, no list of news before there is any, no praise. On GitHub also
set: the one-line description (the sentence, with the words people search for), the
link to the page, five to ten topics, the picture shown when the link is shared
(1280 by 640), `CITATION.cff`, a release with a version.

## Data on Hugging Face

A dataset gets its own entry with a card (licence, language, size, how it was
made, what it should not be used for) and a viewer that opens on readable rows. A
link to the paper in the card ties the two pages together. Load it once signed out.

## If the paper is under review

Look up the rules of the venue: whether a signed preprint may appear, and whether
the submission form binds you not to. The submission itself never links to the signed
repository; it gets an anonymous copy, checked for names with the same script.
