# CHERT1/02 bounded arithmetic checks

## Preregistration — marked packet common divisors

Recorded before execution, 2026-11-23 America/Los_Angeles. Owner: CHERT1.
Standing authorization: the active LR01 connected-researcher allowance. This
is a finite arithmetic check of a derived packet lemma, not an orbit or basin
census. The work remains candidate coordination research.

- Sources: CHERT1/01 final blob `d14940886645ec48505cdcd2fd88ea43220a3bc2`,
  RUTILE1/01 final blob `6dc8da5342277d2956651780e047076b76784d0d`,
  SLATE1/01 blob `aea282eda4847b2ac65f8d2cde642b669c28dbee`.
- Population: exactly the arithmetic progressions
  `b=2**a*q-1`, `p=2*3**(a-1)*q-1`, with positive odd q, `1<=a<=12`,
  `b<2**17`, `p<2**20`, `b>0`, and `b%3 != 0`. There are at most
  65536 odd b. No general forward or inverse Collatz iteration is used.
  Set `d=v2(3**a*q-1)`, `w=(3**a*q-1)//2**d` only.
- Discriminator: verify `gcd(b,w)=gcd(b,3**a-2**a)` and whether its maximum
  is 665. Retain per-a counts, maxima and all maximizing witnesses, the
  fixed proposed witness `(a,q)=(6,239)`, and exact failures if any.
- Separately certify the fixed comparison
  `U-1 < 2/665`, `U=(5-theta)/(4*theta)`, `theta=3**306/2**485`,
  and the sufficient rational comparison `theta>499/500`. Preserve exact
  integer differences, with decimals labeled explanatory only.
- Also produce the finite proof table for a=7,...,11: divisors t of
  `3**a-2**a` exceeding665, least positive j with
  `t*j == 2**a-1 (mod 2**(a+1))`, and the next possible b separated by
  `t*2**(a+1)`. Classify exclusion by the b/peak cap or divisibility by3.
  Trial division ends at the square root of the fixed five integers.
- Resource limits: standard Python library only, one pass over the stated
  progressions, no seeds or adaptive parameter expansion, under10 seconds
  and128MiB. Abort at10 seconds; preserve a partial JSON checkpoint after
  each a and stream its completion to `arithmetic.log`.
- Command: `python -u check_arithmetic.py`, in this directory, launched as
  a detached child with a parent watcher of at most10 seconds. Output:
  `arithmetic.json`; exact code and compact evidence will be committed.
- Favored outcome: keep the analytic common-divisor lemma and use it to
  test the two-cut relaxation with the retained height slab. Adverse outcome:
  preserve the counterexample and weaken or discard the lemma before using
  it. Null/failed execution supplies no evidence and permits no enlarged run.

## Status

Preregistered; not executed at creation. No repository source is modified by
the arithmetic checker. The local source directory is a materialized source
snapshot, not a Git checkout; owned paths are published through Contents API.

## First outcome and fixed row extension

The preregistered pass completed under Python3.12.14 in0.080 seconds,
checking43366 permitted pairs. No gcd or row comparison failed; the maximum
665 occurs twice. No general orbit step or population expansion was performed.

Before the next arithmetic execution, add exactly one fixed comparison:
`U < 3**53/2**84`, equivalently
`4*3**359 + 3**306*2**84 > 5*2**569`. This tests whether the clock slab
already absorbs the original full-source order. Save its exact positive or
nonpositive integer difference in the same evidence. Rerun the unchanged
packet domain once with the same ten-second standard-library limit and
command; no further population, seeds or continuation is authorized by this
extension. If the comparison fails, discard the proposed order absorption.

The fixed row extension completed successfully on the identical43366-pair
domain, with `U < 3**53/2**84` certified by a positive exact integer
difference in `arithmetic.json`. No parameter or candidate was added.
The final script and JSON supersede the initial local checkpoint only by
adding this comparison; the streaming log preserves both completed passes.

## Preregistration — two displaced marked packets

Recorded before execution. New bounded arithmetic discriminator: can two
different short-packet entrance replacements have reciprocal correction
effects, when every other native piece and the final endpoint agree with
the admitted full word? This is a specified finite algebraic population,
not an orbit census or an incoming-path search.

- Premises: CH2.27–34's clock comparison and full-word admission. Both true
  and assigned source values lie in `[B,B*(1+beta))`, with
  `beta=782/781**2`. Nonzero marked displacements have length `N=a+d<=6`
  and are multiples of `2**(N+1)`. Different original source positions
  have disjoint expanded clock intervals because `1+beta<751/750<c`.
- Population: enumerate positive odd `low<T=2**17`, `low%3 != 0`;
  set `a=v2(low+1)`, odd `q=(low+1)//2**a`,
  `p=2*3**(a-1)*q-1<H=2**20`,
  `d=v2(3**a*q-1)>=1`, `N=a+d<=6`.
  For every positive multiple `delta` of `2**(N+1)` with
  `delta*781**2 < 782*low`, take `high=low+delta` and require
  `high%3 != 0`. Do not impose `high<T` or the peak cap on high:
  only one member need be the assigned marked root. Both must have the
  same exact a,d, verified directly from the formulas.
- Exact discriminator: let `D_a=3**a-2**a`. Reduce the rational loss
  `1-C(P;high)/C(P;low) = D_a*delta /
  (high*(3**a*low+D_a))` to a coprime integer numerator/denominator.
  Group equal losses. Report every distinct colliding pair, whether their
  closed entrance intervals are disjoint, and all native packet data.
  Identical pairs are generated once. Never replace exact ratios by logs.
- Coverage: any two displaced marked packets with all other pieces and
  the final suffix anchored must have opposite signs and equal canonical
  losses. Their intervals must be disjoint. Absence of such collisions
  would exclude only that two-packet compensation class; it would not
  exclude displaced connectors, three or more packet changes, or targets.
- Limits: at most65536 odd roots,1500000 replacement pairs, and10000
  collision records; Python standard library, under20 seconds and256MiB.
  Abort and preserve partial data if a ceiling is reached. No parameter
  expansion, general orbit step, sampling, installation or external job.
- Command: `python -u check_pair_balance.py` in this directory, detached
  child with parent watcher20seconds. Persist `pair_balance.json` and
  progress to `pair_balance.log` at each4096-root chunk. Record candidate
  counts, per-(a,d) counts, a deterministic stream digest, every collision
  witness, elapsed time and complete/partial status. Exact code and output
  will be published; no theorem relies on an unavailable raw list.
- Routing: no disjoint collision yields a candidate finite exclusion for
  independent review. A disjoint collision preserves the exact two packet
  replacements for a same-word/time/connector compatibility check; it is
  not a full relaxed tuple. Failure or a resource ceiling leaves this
  finite obligation unresolved and does not authorize a larger search.

### Outcome and the single surviving collision

Completed in0.815seconds under Python3.12.14, about50MiB maximum RSS:
65536 odd roots inspected,117347 replacement pairs,117346 distinct losses.
There is exactly one distinct collision, with disjoint entrance intervals:
`19145 -> 19153` for packet10 and `92443 -> 92555` for packet110.
Both losses equal `2/275017927`. All four exact native packet records are
in `pair_balance.json`. Thus scalar pair-ratio injectivity is FALSE. These
independent packets do not yet share a feasible word or original clock.

### Preregistered witness placement check

Before execution, check only that collision on the inherited count/clock
interface. The actual root pairs for opposite replacements are exactly
`(19145,92555)` and `(19153,92443)`, in either chronological order.
For each of those four ordered pairs (v,z), inspect exact integers
`1<=N<=240`, `1<=R<=min(N,146)` satisfying
`1 <= 2**N*z/(3**R*v) <= U` with the original485/306 U.
These are necessary segment coefficients on the same original target;
240 is the deliberately weaker complete future cap and does not charge
another future. Preserve every retained pair and the exact ratios.

If no pair survives, stop at coefficient admission: do not execute any
trajectory. If at least one survives, follow only the four named roots to
their first2, capped at240shortcutsteps each, preserving full words/states
and whether a partnered root appears with its required counts. This is at
most960steps on the single collision witness, not a basin expansion.
Every root is below M_A and above3^6, so the inherited finite premise covers
that stopping horizon. A trajectory failing to reach2 within the cap is a
failed premise check, not permission to extend it.

Command: `python -u check_pair_placement.py`, detached child with watcher
10seconds; standard library,128MiB, at most4*240*146 coefficient cases and
960conditional native steps. Stream progress to `pair_placement.log` and
persist `pair_placement.json` after each ordered pair / completed future.
If the witness is removed, attribute the first failure to the retained
count/clock or deterministic connector prior; it proves no extra scalar
penalty. If it survives, retain the exact missing original entrance,
outside pieces, minimum and full ledger rather than declaring attainment.

The witness placement check completed in under0.1seconds. Two ordered
pairs have no coefficient admission. The other two require(221,138) or
(180,115), while their deterministic starting-root futures reach2 after
87 or99steps. All four full futures were retained (80,99,133,87steps;
399steps total), and none contains its partner. Thus the unique scalar
collision cannot be placed in one native target word. The221-step case
already fails the sharper219-step observed clock; its full future confirms
the same disposition on the deliberately weaker240-step test.

### Independent reproduction allowance

For independent evidence review, rerun this same finite population once
using the15 native residue classes for(a,d), a+d<=6, rather than the
author's direct odd-root generator. Use the identical strict bound
`delta*609961<782*low`, exact rational loss, three-unit tests and collision
coverage. Reproduce the four fixed futures independently. No new values,
rows, seeds or horizons are included. Limits remain20seconds,256MiB and
960native steps. Preserve the independent code and compact output as
`verify_pairs.py` and `verify_pairs.json`, with a streaming log if useful.
Agreement checks the finite obligation; it does not promote the result or
replace semantic review of its reduction from the relaxation.

Independent reproduction completed under Python3.12.14 in1.171seconds,
maximum RSS40540KiB. It agrees on all117347 pairs,117346 distinct losses,
the unique collision,97820 coefficient cases, and399 native steps with
no partner hits. Code/output/log are `verify_pairs.py`, `verify_pairs.json`,
`verify_pairs.log`. The distinct residue generator provides independent
evidence reproduction; the reviewer also accepted the population reduction
and conditional two-displaced-packet exclusion after the statement-scope
repairs recorded in work section13. No run remains partial or active.
