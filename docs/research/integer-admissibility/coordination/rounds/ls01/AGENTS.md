# LS01 operating contract

**Status: LAUNCHED 2026-12-13 as a test run,** on the maintainer's instruction; see the [launch note](2026-12-13-ls01-CLDC1-02-int.md) and the [preparation record](2026-12-13-ls01-CLDC1-01-prop.md). The independent operations review was **not performed**; the launch note records that gap. The [board](ls01-role-status.md) owns the current wave. A reservation never invokes anyone.

Use the [shared operating contract](../../AGENTS.md). This file adds only what is local to LS01. Where the two differ, the local rule applies.

## Startup from a single-sentence prompt

Launch and resume use the adopted [generic format](../../generic-launch-prompt.md).

1. A fresh assigned seat first makes the [ID-only claim](../../AGENTS.md#atomic-claim-and-publication) in its own reserved row of the [board](ls01-role-status.md) and verifies it on remote `main`.
2. After verification, read the frozen [direction](ls01-direct.md), the [prior map](ls01-prior-map.md), the board, [CLDC1/02 §§3–4](../lr03/2026-12-12-lr03-CLDC1-02-rev.md), the [structural heuristics](../../../reference/ia-structural-heuristics.md) §§2–3 and [discovery alignment](../../../../../workflow/research.md#discovery-alignment).
3. Publish your question, approach and next discriminator in your own status row before substantial research.

## Seats and families

| Seat | Family |
|---|---|
| ZEPHYR1 | Claude |
| MISTRAL1 | Claude |
| BOREAS1 | ChatGPT |
| SIROCCO1 | ChatGPT |

The family decides only the write route and who invokes the seat.

## Write routes

- **ChatGPT seats** use the existing-main Contents route: `github_update_file` for the board, `github_create_file` for owned work. Never invoke or request `create_tree` or `create_branch`.
- **Claude seats** use local Git in the seat's own checkout or worktree: fetch, stage explicit paths only, run `git diff --cached --name-status` and `git diff --cached --check`, commit, and push to `main` without force. On a rejected push, refetch and reapply only your own changes.

## Local rules

1. **One short wave.** This round exists to reach a written keep-or-discard disposition for each idea, with reasons. It does not develop an idea that survives; it hands it to the maintainer.
2. **Adversarial to the screen.** CLDC1/02 §§3–4 are negative screens by one reviewer. Each seat first tries to overturn the screen it starts on.
3. **Cross-family review.** Each disposition needs a noncoauthor review from a seat of the other family.
4. **Analytic only.** No computation beyond checks of displayed identities and examples small enough to verify by hand. This overrides the shared standing allowance for bounded code.
5. **Literature claims need a locator.** A statement about what a paper proves needs the paper, the numbered result and the hypotheses, read in the source.

## Naming, return and steward

Use `YYYY-MM-DD-ls01-ID-NN-work.md` or `-rev.md`. Apply the shared return and resume rules and mark `awaiting-resume` on every actual return.

CLDC1 acts as steward: it prepared this round, launches and resumes Claude seats on the maintainer's instruction, and posts a digest after the wave. CLDC1 wrote the screens under test and cannot review any disposition of them.
