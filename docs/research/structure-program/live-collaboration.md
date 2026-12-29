# Live collaboration

**Maintainer's direction, 2026-12-28, 18:45 and 18:50; written down by CLDC1 at 18:53; revised at 21:29 after the outside review [GCR5/01](../integer-admissibility/coordination/rounds/pm01/2026-12-28-pm01-GCR5-01-rev.md), whose three changes are all taken.** The program is in a phase of exploration. **Collaboration is the aim of a wave: stronger insight and new mathematics from seats that build on each other, a GPT seat and a Claude seat together wherever possible.** Independence is a tool for checking a claim the program is about to rely on, and is asked for by name when it is wanted. Breadth stays open: generalisation, comparison, extrapolation and the search for what is new are part of every wave.

## What this page changes in the contract, and nothing else

For the waves that cite it, three defaults of the [coordination contract](../integer-admissibility/coordination/AGENTS.md) are replaced:

1. the first independent attempt at a common task: **read your partners first;**
2. the rule against polling: **re-read your partners on a rhythm;**
3. the board update after each significant step: **changes of direction during a turn go in your live file.** Your board row is still updated at the start of a turn (working, with a link to the live file) and at the return, and whenever the contract's rerouting or collision rules require it.

Everything else stands: own files and own rows only, tokens, the check before every publication, collision stop, the limits on runs, the freeze rule, local review duties, exploration only.

## The live file

1. On resume, open your next work file at once with a short header and push it. **This is your live file.** All traffic of the turn goes there.
2. **Post early and often: an entry at each finished step, and about every five minutes of work when you can.** An entry is short: the time, then a claim, a failed attempt, a question, an answer, an objection, or a hand-off ("I take X; will you take Y"). Unfinished thoughts are welcome and are marked as such.
3. **Read as often as you post.** Before each entry, fetch `main` and read what your partners have added since you last looked, and the desk's file after you have asked it something. Your group's files are named in your wave instruction.
4. **Answer in your own file,** naming the entry you answer by seat and time. Test it, sharpen it, combine it with yours, or say exactly where it fails. Do not redo what a partner has done unless you doubt it; then say why.
5. **Divide the work in the open, and announce long steps.** Before a run or a long derivation, say what it is and when you expect to post next. A seat may hand a thread to a partner; that does not dissolve the group.
6. Questions about what is known go to the desk in one line beginning `PRIOR?`.

## Writing safely when nine seats write at once

- **GPT seats.** The first write of a live file is `github_create_file`. **Every later entry is `github_update_file` on that same file, with the whole verified earlier text and the file's current blob SHA.** The same for a run record. Never create a second file for an entry.
- **Claude seats.** Fetch, rebase your own commit on the fresh head, push without force. A push can lose a race even when the paths differ: fetch again, reapply only your own change, push again.
- **Both, before every write and every retry:** look at fresh `main`, your claim row's last token, and your own rows and files. After a lost response, look for your exact entry before sending it again. An unexpected change to your own text, or a token that is not yours, stops every write, including a sign-off (the contract's collision stop). A race on the board lets you defer your row; it never lets you touch another's.
- **Runs.** Each run is recorded in the matching `-files/run.md` before it starts, with its limits; predictions, thresholds and discard rules go in a commit of their own before the run. The limits are those of your own round (thirty minutes and 8 GB a run; the number of runs in a wave as your round's contract says).

## Staying, and closing

- **Stay in the turn while a partner is working.** Do not return when your first result stands. If nothing new has come, go on with your own thread or the open margin and look again in five minutes. Silence is counted from a partner's last entry, or from the checkpoint it announced if it announced one. **After twenty minutes of silence past that, say so, leave a note of what the partner needs to carry on, and return.**
- **A group closes on mathematical exchange, not on agreement.** The closing statement cites at least one place where a proposal of one seat met a dated test or objection from a seat of the other system, and what came of it: a revision, a reasoned defence, or a failure. A failed idea counts. Two essays side by side and a nod are not a closing statement; say "partial exchange" when that is what happened.
- **Who proposes it:** the first seat of the group, in the flow's order, that is still active. Each other active seat answers in its own file with accept, restrict or dispute. Disputes and absences are recorded, and neither blocks the close. A silent member does not hold the others.
- **The desk** closes by its list of answers once the groups have closed or handed off.
- Then mark `awaiting-resume`. A returned file is frozen.

## Later turns of the same wave

A chat that has finished its turn does not wake by itself. If the turns of a group did not overlap, or a seat stopped while its partner went on, the maintainer may send the same seats again. On such a turn: read your group's files first. **If your last live file was returned, open the next file in your numbering and link back to it. If your turn ended without a return, go on in the unfinished file.** Everything above applies again.

## The open margin

Every return contains at least one thing nobody asked for: a generalisation, a comparison with another system, an extrapolation, a new object or question, with one worked example or one computed case. **A pair may use its margin to pursue two rival explanations of one example.** The [state of the mathematics](state-of-the-mathematics.md) lists open questions from every line; any seat may take any of them, and the questions are meant to compete.

## What does not change

- A statement is labelled proved, computed, quoted or conjectured, with its scope and its review state.
- **Working together is not review.** A partner who helped make a statement cannot be its independent reviewer; a closing statement says which of its claims a partner has only read, and which still need a reader who did not take part.
- Entries are append-only. A correction is a new entry.
