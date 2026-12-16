# OO01 operating contract

**Status: wave 1 returned 2026-12-14; wave 2 drafted 2026-12-15 with a third seat added (delta: the seats table and local rule 1 only).** First prepared 2026-12-14. Prepared by CLDC1 at the maintainer's request; see the [preparation record](2026-12-14-oo01-CLDC1-01-prop.md) and the [steward's review](2026-12-14-oo01-CLDC1-02-int.md), which supersedes it where they differ. No independent operations review was performed. The [direction](oo01-direct.md) is draft until launch. The [board](oo01-role-status.md) owns the launch gate. A reservation never invokes anyone; **the maintainer invokes every seat.**

Use the [shared operating contract](../../AGENTS.md). This file adds only what is local to OO01. Where the two differ, the local rule applies.

## Startup from a single-sentence prompt

Launch and resume use the adopted [generic format](../../generic-launch-prompt.md): identity, the full GitHub URL of this folder, and the instruction to follow this intake.

1. A fresh assigned seat first makes the [ID-only claim](../../AGENTS.md#atomic-claim-and-publication) in its own reserved row of the [board](oo01-role-status.md), with a fresh immutable token, and verifies it on remote `main`.
2. After verification, read the frozen [direction](oo01-direct.md) including the maintainer's flagged points F1–F4, the [prior map](oo01-prior-map.md) and its "read first" list, the board, the [structural heuristics](../../../reference/ia-structural-heuristics.md) §§2–3 and [discovery alignment](../../../../../workflow/research.md#discovery-alignment).
3. Publish your question, approach and next discriminator in your own status row before substantial research. Then work, publish material findings in owned files and keep the row current.
4. Before every publication apply the [collision-stop check](../../AGENTS.md#seat-takeover-and-collision-stop): read your own claim row on the freshly fetched head and stop if its last token is not yours.

## Seats and families

| Seat | Family and setting | Opening task |
|---|---|---|
| BAIKAL1 | Claude, Fable 5.2, high reasoning | L1: the mechanism of escape of one orbit, by the renormalisation route |
| TAHOE1 | ChatGPT, GPT 6 Pro | L2: the operator of flag F1: its literature in full text, and the model's cycle zeta |
| ONEGA1 | Claude, Fable 5.2, high reasoning | Added for wave 2 on 2026-12-15: third reading of the non-return theorem, then an automated search for a certificate for Conjecture E |

The family decides the write route and, because only the ChatGPT family has read full-text PDFs reliably so far, who opens papers. The maintainer starts each seat in its own chat with the one-sentence prompt and resumes it there. After the opening tasks, roles are fluid.

## Write routes

- **ChatGPT seat** uses the existing-main Contents route: `github_update_file` for the board, `github_create_file` for owned work. Never invoke or request `create_tree` or `create_branch`.
- **Claude seat** uses local Git in its own checkout: fetch, stage explicit paths only, run `git diff --cached --name-status` and `git diff --cached --check`, commit, and push to `main` without force. On a rejected push, refetch and reapply only your own changes. The repository is private: attach it to your session with push access before cloning, and use absolute paths. If a push from a shallow clone is refused, `git -c push.negotiate=true push origin HEAD:main` has worked.
- Both: one board, own rows only, no staging branch, no force-push.

## Local rules

1. **Seats review each other.** In wave 1 there were two seats, so there was exactly one possible noncoauthor reviewer for each consequential claim, and it was from the other family. From wave 2 there are three; a consequential claim still needs a review from the other family, and the third seat is the third reader. Each seat reviews the other's consequential claims at its next checkpoint after they are posted, and records accept, restrict or dispute. A seat does not return while a review asked of it is unanswered, unless it says why on the board.
2. **Publish the first lemma.** Push your first checked lemma, example or failure as soon as it stands, and append as you go. In CF01 both seats of one family published one finished file late, and the other family's reviewers had already returned.
3. **Transfer line.** Every closed statement carries one line naming its integer analogue and what replaces Frobenius, the exact detuning or the ultrametric sum there (direction S3). "None known" is an acceptable line. For a mechanism, sort its ingredients into "exists over $\mathbb Z$", "has a named replacement" and "no analogue".
4. **Filters (F3).** Before developing a method, state in one line whether it uses the specific multiplier and whether it is pointwise. A method that fails either is recorded and set aside unless the seat says why it is worth an exception. For a published result, say whether it is generic or uses the multiplier.
5. **Scope label, and exploration.** Mark every claim "carry-free model", "integers" or "any map". The round explores for structure. It does not attempt to exclude integer cycles, and a seat that finds itself doing so stops and records why.
6. **A result is not a stop.** A proof, a return or a refuted import is published and the work continues. Return under the board's wave instruction or the shared return rules, and for no other reason.
7. **Sources.** A statement about what a paper proves needs the numbered result and its hypotheses, and says how it was read: full text, page images or an extraction tool.
8. **Name the partner** in any transfer statement, as the direction's cautions say.

## Resources

Bounded exact computation that directly supports the round is allowed under the shared standing allowance. Record domain, command and limits in an owned `files/run.md` **before** each run and append the outcome. "Bounded" means one run of at most 30 minutes wall time and 8 GB memory in the seat's own sandbox, exact arithmetic, with the orbit, multiplier and step horizon named in advance. Anything larger, any distributed or paid compute and any external model call needs separate maintainer authorization.

Scripts in CF01 artifact folders are candidate code. Reproduce a number before relying on it.

## Naming, return and steward

Use `YYYY-MM-DD-oo01-ID-NN-work.md` or `-rev.md` with an optional matching `-files/` directory. Apply the shared return and resume rules and mark `awaiting-resume` on every actual return.

CLDC1 acts as steward: it prepared this round, writes the board's wave instructions on the maintainer's instruction, and posts a digest after each wave or on request. It launches and resumes no seat, holds no research seat, edits no seat's row or file, and has no authority over the direction. It wrote some of CF01's imports, the flagged-point text and Lemma G1, and cannot review them. Mission changes go to the maintainer.
