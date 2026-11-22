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

