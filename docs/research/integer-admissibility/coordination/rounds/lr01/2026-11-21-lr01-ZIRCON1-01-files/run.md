# ZIRCON1 fixed checks — preregistration and run record

Created 2026-11-21 21:32 -0800 (America/Los_Angeles), before execution.
Owner: ZIRCON1; paired work: ../2026-11-21-lr01-ZIRCON1-01-work.md.
Authorization: active LR01 standing bounded-code allowance. Status: registered.

## Question and exact scope

Check the fixed rational comparisons in the proposed low-rank-break theorem,
and two explicit native recovery controls already derived analytically:
m=32767 (nine odd transitions to its first odd crossing above 2^20);
and X=8284501, ten shortcut steps to m=24271, then its specified
13-odd-transition recovery to 1180979. Also check the symbolic two-chain
control at the three fixed parameters t=0,1,23. No integer-carrier enumeration,
basin census, inverse-tree search, model job, optimization, or random sampling.

The discriminator is whether the claimed strict rational gap below the
quarter-alignment correction requirement is true, and whether the exact
controls have the stated native words, minima and rank maps. A comparison
failure suspends the affected theorem; a witness failure suspends the
corresponding example. A pass is a fixed arithmetic/witness check, not
coverage or an independent proof review.

## Command, environment, limits and preservation

From this directory:
python -u verify_low_rank.py

Python standard library only; no installation. Hard domain: four rational
case comparisons (d=5,6,7,8), the d>=9 common bound, five fixed integer
comparisons, and five fixed finite paths, each at most 32 shortcut steps.
Resource ceiling: one process, 30 seconds, 128 MiB working memory.
Use the platform execution session as the connected-GPT equivalent of a
detached run. Each check is printed with flush and checkpointed to
checks.jsonl; final exact fractions and full witness paths go to
fixed_checks.json. The code preserves partial evidence on a later failure.
No missing result is inferred from absence of a counterexample.

Baseline: main fd0418430bd1e056f30ae6487255851ae4ca1ba6.
SRRA blob 722ecd72d2ac3cc1b94b38eaa68e1e476faf1af5;
frozen LR01 direct blob 7de2a20735d05c8a5342eab12df3a595b064785b.
Unpublished delta: the paired ZIRCON1 candidate proof and this fixed checker.

## Outcome

Completed 2026-11-21, America/Los_Angeles. All 15 registered checks passed
with exit code 0, under Python 3.12.14. Five rational cases, five integer
comparisons and five native paths were checked. No domain was expanded.
The execution used the connected platform command session and completed
within its initial one-second yield; each check was flushed and preserved
before the next. Final status and full exact evidence are in fixed_checks.json;
checks.jsonl retains the sequential checkpoints. Independent semantic review
of the theorem and control statements is recorded in the paired work file.


## Phase 2 — one-break structure and exact exclusion comparisons

Registered 2026-11-21, America/Los_Angeles, before execution.
Question: do the finitely displayed rational bounds in the analytic
one-downward-break proof lie below the same complete correction requirement,
and does the already saved attached path provide the stated one-break
control on its first 20 steps at the changed threshold B'=90000?

Population is fixed: six correction-bound cases (q=4, q=5, q=6 in
three explicit minimum intervals, and q>=7); four linear minimum-ascent
inequalities; the single cutoff comparison at 27000; two integer
source/time comparisons; the twelve-gap lower bound; the required
logarithmic-floor comparison; the twelve-past spacing comparison; and
one already saved 20-step prefix. Total: 17 named fixed checks.
No path enumeration, parameter scan, inverse-tree search, optimization,
or new basin computation. The control changes the row and numerical band.

Command from this directory: python -u verify_one_break.py
Standard-library Python; one process, 30 seconds and 128 MiB.
Each named check is flushed and saved in one_break_checks.jsonl.
Final exact fractions, rank graph, components, source/time allocation,
entrance, word, horizon and omitted conditions go to one_break_checks.json.
A failed comparison suspends the affected proof case; a failed control
suspends that illustration. A pass is not a semantic proof or coverage.

Inputs are the existing fixed_checks.json saved path and the new analytic
proof in the paired work. Source cutoff: CHERT1/01 blob
6b7401533fcb313276265503d6698a4a5cce307f (CH1-D's exact-object
descent consequence and the stronger-prior packet comparison);
SRRA blob 722ecd72d2ac3cc1b94b38eaa68e1e476faf1af5.
The exact direct and inherited finite recovery premises are unchanged.

### Phase 2 outcome

All 17 named fixed checks passed with exit code 0 under Python 3.12.14.
The 30-second command completed within its initial one-second yield.
The arithmetic uses exact integers and Fraction values. The only native
path inspected is the preregistered prefix of the previously saved path.
Every completed check was flushed and preserved sequentially; no failed
or partial check was discarded and no population was expanded.
The control is exactly 20 shortcut steps with nine odd sources, one
downward low break at B'=90000, and ten paid suffix steps after its
first low root. Its target omissions are explicit in the evidence.
Semantic review of the proof remains separate and is recorded in the
paired work file.


