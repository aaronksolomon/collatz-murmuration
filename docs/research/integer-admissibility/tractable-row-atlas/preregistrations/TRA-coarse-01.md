# TRA Coarse Alphabet 01

Date: 2026-09-08. Status: preregistered before coarse-answer evaluation.
Authorization: four-step continuation, TRA-05/E4. The nine canonical carriers
are now empty; the old complete carrier order audit has no SC2 failure.
No new row census or statistical zero classifier is included.

## Domain And Discriminator

Use every physical rooted word on $(n,u,z)=(21,13,8),(22,13,9)$:
$203490+497420=700910$ records. For original critical answer $(k,A,r_2,r_3)$
and nonnegative precision pair $(b,c)$, retain

```math
(k,A,[r_2]_{2^{b'}},[r_3]_{3^{c'}}),\qquad
b'=\min(b,k),\quad c'=\min(c,u-A).
```

Full rooted prior, not canonical-only prior. Each answer is the complete
union of fine carriers; proper means at least two distinct necklaces and
two canonical phases. No arithmetic rejection removes physical members.

Panel: for $b\in\{z-2,z-1\}$ let $c_*(b)$ be the least $c\ge0$ with
$2^b3^c>V$, and test every $c\in\{0,\ldots,c_*+1\}$.
Here $V=807,312$ and the exact primary panels are

```math
\begin{array}{c|c}
n=21 & \{6\}\times\{0,1,2,3,4\}\ \cup\ \{7\}\times\{0,1,2,3\}\\
n=22 & \{7,8\}\times\{0,1,2\}.
\end{array}
```

Add $(0,0)$ type-only, $(z,0)$ overdisclosure and full-precision controls
on each row: 21 total row/precision instances. Full precision replays the
original carrier partition, properness and prefix-window rejection counts.
The $(z,0)$ control must retain a singleton answer containing $0^z1^u$;
those $z$ decoded zeros determine the entire fixed-composition word.

**G0:** coarse CRT integers in $[1,V]$, retaining only those whose first
$b'$ actual states (including both ends) stay in $[1,V]$. These bits are
determined by the disclosed dyadic residue. **G1:** further require the
actual first-critical prefix to have exactly the disclosed $(k,A)$ and
all its states in $[1,V]$. The critical threshold is
$n+u-\lfloor\log_2D\rfloor$. G1 does not use hidden words, full-lap
closure, residual envelopes, repeats, basin facts or the tested target fiber.
Precompute the actual prefixes of the $807+312$ hypothetical integers;
this is a stronger licensed test, not extra physical observation.

For each gate, a ternary gain is an answer with no retained integer whose
same-$(b,c=0)$ parent retains at least one. The primary event is a precision
pair with **every answer proper** and **at least one ternary gain**.
Report all-proper window-only rejection separately; do not credit it as
new phase leverage. Preserve the strongest surviving answer and all
nonproper counteranswers through the complete answer CSV and source join.

Prospective near-worst forecast: no primary-panel precision pair achieves
that joint event. Coarsening may retain properness or useful rejection
separately. This is an exact finite forecast, not a probabilistic model of
zero. Score G0/G1 separately; do not redefine success after seeing outcomes.

## Outcome Routes

- Joint event: preserve the proper partition, exact new rejection and worst
  survivor; next gate is a bounded second query whose connecting prefix arc
  is disclosed, with accumulated-transcript properness. Not a winning game.
- All proper, no ternary gain: preserve gate candidate sets and absorption
  counts; terminal no-gain statement for this alphabet/gate/panel, or export
  a precise independent-constraint debt.
- Useful gains only alongside nonproper answers: preserve an exact offending
  answer per precision and its source members; finite properness/rejection
  tradeoff, not unrestricted reconstruction necessity.
- Every answer rejects under a proper rule: independently replay as a finite
  one-query certificate; do not extrapolate to a row family.
- Cap/model discrepancy: completed instances and current partition remain
  durable; repair the precise mismatch or unfinished domain before claims.

## Operation

`tools/probe_tra_coarse.py`; detached runner `tools/run_tra_coarse.zsh`;
session `tra-coarse-01`; deterministic. Source members SHA256
`e6c95f148c1dcdab8a53967dff9e10c503b512ffb038243ee53cea97d9673f1d`;
full classes SHA256
`adf924ac29df196efa298f123e6636cd95a5f33c8598dbecfa026d144dbba32b`.
Source filenames are `TRA-root-01-members.csv` and `TRA-root-01-classes.csv`
under `working_data/tractable-row-atlas/`.

Cap: 180 seconds, 256 MiB output, 3 GiB RSS. Pin tool/preregistration and
sources before evaluation. Stream source progress and current partition
counters at most 1.5 seconds apart; preserve accepted source rows or a
durable replayable source-prefix cursor before the next chunk. Each complete
answer record retains key, membership counts, properness, G0/G1 counts and
baseline gains. Store candidate-prefix records, selected complete witnesses,
per-instance summaries, events/checkpoint and full stdout/stderr log.
Source/key joins recover every physical membership, so no raw duplication
is required. Unfinished answer partitions cannot certify all-answer properness.

Launch `screen -dmS tra-coarse-01 /bin/zsh tools/run_tra_coarse.zsh`.
Exclusive prefix `TRA-coarse-01`; status
`tail -n 3 working_data/tractable-row-atlas/TRA-coarse-01.log`.
Update the shared `TRA-c01-01-summary.md`; one factual ledger entry for the
completed entrance/order/alphabet round. No per-run empirical promotion.
