# TRA Connected Endpoint 01

Date: 2026-09-08. Status: preregistered before evaluation.
Authorization: user's intelligent continuation; local TRA-05/C1.

## Exact Domain And Predicate

Use the complete rooted prior on $(n,u,z)=(22,13,9)$, $D=2599981$,
$V=312$, critical charge $L=14$. Select all 70 G1-surviving answers
of the all-proper first query $(b,c)=(1,4)$: 71,940 rooted words.
For first bit $a$, query root one at $(b,c)=(1,5+a)$; no ternary
precision clips. Join neighboring roots by profile and rotation modulo 22.
Never discard a physical member using an integer-state gate.

For first answer $o$, second answer $o'$, and same-root $(2,5)$ answer
$h$, retain the full accumulated physical child and

```math
B=G_1(h),\qquad J=\{x\in G_1(o):T(x)\in G_1(o')\}
 =\{x\in B:T(x)\in G_1(o')\}.
```

G1 is exactly the existing CRT, first-critical-type and decoded-prefix
all-state-window gate, with no closure, residual envelope or basin test.
Recompute all 312 candidate traces. Proper means at least two necklaces
and two canonical phases in each full child, including rejecting children.
A conditional query is admissible iff every attainable child is proper;
it wins iff additionally every child has empty $J$.

`TRA-S36` supplies an independent test: the joint physical key is exactly
$(h,R)$, where $R$ is the zero-, one- or two-bit word beyond the first
critical endpoint decoded from the two critical types. Replay those bits
and extra windows directly on each candidate in $B$. Compare with transported
G1, and distinguish baseline rejection, extra endpoint rejection, empty
second marginal, and rejection with both marginals nonempty. A raw joint
miss already explained by $B=\varnothing$ is not an endpoint gain.

Controls: both physical observations and rooted affine numerator transport;
bidirectional key equivalence; zero-deficit $R=\epsilon$ gives $J=B$;
each parent has at most $6(1+d)$ children for deficit $d\in\{0,1,2\}$,
at most two surviving children, and each child at most one integer.
Preserve complete child memberships, rejected-candidate endpoint traces,
nonproper answers and all survivors.

## Forecast And Branches

The scoped near-worst forecast is some endpoint rejection but at least one
admissible non-firing survivor; an inadmissible whole query is a distinct
adversarial outcome, not support for that prediction. Zero-deficit absorption
is proved and earns no predictive credit. No statistical confidence claim.

Map complete outcomes to TRA-05/C1: all-proper closure → independent
certificate replay; partial useful rejection → C1T with full surviving
transcripts; nonproper answer → declared conditional-query boundary and
coarser-endpoint question; no endpoint gain → exact primitive boundary.
Cap/mismatch preserves cursors and stops for repair. No larger query alphabet
or row panel is authorized by a failed condition.

## Operation And Pins

Tool `tools/probe_tra_couple.py`, wrapper `tools/run_tra_couple.zsh`.
Source SHA256 pins:

- Full rooted members: `e6c95f148c1dcdab8a53967dff9e10c503b512ffb038243ee53cea97d9673f1d`.
- Full fine classes: `adf924ac29df196efa298f123e6636cd95a5f33c8598dbecfa026d144dbba32b`.
- Necklace words: `373af0b1dae91695c7f7befe1ad67f0dcf931ab2ff9eb3be90485282299006bb`.
- Frontier answers: `ab34e6157f2c22b46e9d7c008a46253237e0a51c339bca52feb67fef00f9d179`.

Read all 700,910 source records, join the 71,940 selected words; maximum
1,260 children. Deterministic, no sample seed. Cap 120 seconds, 128 MiB
data, 3 GiB RSS. Hash preregistration, tool and helpers before evaluation.
Exclusive output prefix `TRA-couple-01` under `working_data/tractable-row-atlas/`.
Stream member CSV, child JSONL, candidate prefixes, case CSV, events and
atomic checkpoints at most 1.5 seconds apart, including source cursors.

Launch `screen -dmS tra-couple-01 /bin/zsh tools/run_tra_couple.zsh`.
Status `tail -n 3 working_data/tractable-row-atlas/TRA-couple-01.log`.
Record status and counters in the shared `TRA-c01-01-summary.md`; one
factual ledger entry at completion of this continuation round.
