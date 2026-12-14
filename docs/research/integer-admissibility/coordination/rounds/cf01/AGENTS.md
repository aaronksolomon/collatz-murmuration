# CF01 operating contract

**Status: READY, revised 2026-12-13 after LS01.** Prepared by CLDC1 at the maintainer's request; see the [preparation record](2026-12-13-cf01-CLDC1-01-prop.md) and the [pre-launch note](2026-12-13-cf01-CLDC1-02-int.md), which records what LS01 changed here. No independent operations review was performed; the LS01 run is the only operational evidence. The imports are checked by the seats under local rule 1. The [board](cf01-role-status.md) owns the launch gate. A reservation never invokes anyone; **the maintainer invokes every seat.**

Use the [shared operating contract](../../AGENTS.md). This file adds only what is local to CF01. Where the two differ, the local rule applies.

## Startup from a single-sentence prompt

Launch and resume use the adopted [generic format](../../generic-launch-prompt.md): identity, the full GitHub URL of this folder, and the instruction to follow this intake.

1. A fresh assigned seat first makes the [ID-only claim](../../AGENTS.md#atomic-claim-and-publication) in its own reserved row of the [board](cf01-role-status.md), with a fresh immutable token, and verifies it on remote `main`.
2. After verification, read the frozen [direction](cf01-direct.md), the [prior map](cf01-prior-map.md), the board, [CLDC1/02 §5](../lr03/2026-12-12-lr03-CLDC1-02-rev.md#5-can-channel-1-close), [CLDC1/01 §6](../lr03/2026-12-11-lr03-CLDC1-01-rev.md), the [structural heuristics](../../../reference/ia-structural-heuristics.md) §§2–3 and [discovery alignment](../../../../../workflow/research.md#discovery-alignment).
3. Publish your question, approach and next discriminator in your own status row before substantial research. Then work, publish material findings in owned files and keep the row current.
4. Before every publication apply the [collision-stop check](../../AGENTS.md#seat-takeover-and-collision-stop): read your own claim row on the freshly fetched head and stop if its last token is not yours.

## Seats and families

| Seat | Family |
|---|---|
| TIBER1 | Claude |
| RHONE1 | Claude |
| INDUS1 | ChatGPT |
| VOLGA1 | ChatGPT |

The family decides only the write route. The maintainer starts each seat in its own chat with the one-sentence prompt and resumes it there. Roles are fluid and the starting angles on the board are suggestions.

## Write routes

- **ChatGPT seats** use the existing-main Contents route: `github_update_file` for the board, `github_create_file` for owned work. Never invoke or request `create_tree` or `create_branch`.
- **Claude seats** use local Git in the seat's own checkout: fetch, stage explicit paths only, run `git diff --cached --name-status` and `git diff --cached --check`, commit, and push to `main` without force. On a rejected push, refetch and reapply only your own changes. A seat never works in another seat's checkout. The repository is private: attach it to your session with push access before cloning, and use absolute paths. If a push from a shallow clone is refused, `git -c push.negotiate=true push origin HEAD:main` worked for the steward.
- Both families: one board, own rows only, no staging branch, no force-push.

## Local rules

1. **Check the imports first.** Before building on them, each seat independently checks the odd-row obstruction and the one-valley theorem ([CLDC1/02 §§5.1–5.3](../lr03/2026-12-12-lr03-CLDC1-02-rev.md#5-can-channel-1-close)) and records accept, restrict or dispute in owned work. CLDC1 wrote them and cannot review them.
2. **Cross-family review.** A consequential claim needs a noncoauthor review, from a seat of the other family where one is available. Record the exact disposition.
3. **Transfer line.** Every closed statement about the model carries one line naming its integer analogue and the hypothesis that fails there or the bound that replaces it. The model is a means; the assigned phenomenon is root and entrance separation over the integers.
4. **Scope label.** Mark every claim "carry-free model". Nothing in this round is a statement about integer cycles.
5. **Small cases are welcome.** A hand-worked row that shows why a word closes or fails is a finding.
6. **Publish early.** Push your first checked lemma, example or failure as soon as it stands, and append to that file as you go. Do not hold a finished file on disk. In LS01 a stopped seat had a complete file unpublished and it had to be recovered by hand.
7. **A result is not a stop.** Finding a cycle, proving a lemma or refuting an import is published and the work continues. Return under the board's wave instruction or the shared return rules, and for no other reason.
8. **Name the partner.** The carry-free partner of an integer map is not canonical ([prior map](cf01-prior-map.md), LS01 row). A transfer line under rule 3 names the multiplier $m$, the integer map and the digit or lift convention that relates them.
9. **Sources.** A statement about what a paper proves needs the numbered result and its hypotheses. Say how you read it: full text, or through an extraction tool. A seat that cannot open the PDF says so and asks a seat that can.

## Resources

Bounded exact computation that directly supports the round is allowed under the shared standing allowance. Record domain, command and limits in an owned `files/run.md` **before** each run and append the outcome. In this round "bounded" means: one run of at most 30 minutes wall time and 8 GB memory in the seat's own sandbox, exact arithmetic, with rows, multipliers and fields named in advance. Anything larger, any distributed or paid compute and any external model call needs separate maintainer authorization.

CLDC1's scripts in the LR03 artifact folders are candidate code. Reproduce a number before relying on it. All outputs remain candidate evidence until Codex reproduces them.

## Naming, return and steward

Use `YYYY-MM-DD-cf01-ID-NN-work.md` or `-rev.md` with an optional matching `-files/` directory. Apply the shared return and resume rules and mark `awaiting-resume` on every actual return.

CLDC1 acts as steward: it prepared this round, writes the board's wave instructions on the maintainer's instruction, and posts a digest after each wave or on request. It launches and resumes no seat. The steward holds no research seat, edits no seat's row or file, and has no authority over the direction. It wrote the imports and cannot review them. Mission changes go to the maintainer.
