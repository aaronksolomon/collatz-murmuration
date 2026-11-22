# CHERT1/01 bounded checks

## Preregistration — fixed native high-arrival/ascent control

Recorded before execution, 2026-11-21 America/Los_Angeles. Owner: CHERT1.
Standing authorization: active LR01 connected-researcher allowance in local
AGENTS.md. This is one fixed symbolic construction check, not a basin census,
inverse-tree search, or coverage calculation.

- Source baseline: SRRA blob `722ecd72d2ac3cc1b94b38eaa68e1e476faf1af5`,
  CSA1 blob `18bdcd5515ef05868809baeed3cf3ecc7c421be5`, and Paper 22/v4
  Theorem 10 / Corollary 12 (gap graph definition only).
- Population: exactly `(d,e,a)=(15,10,14)`, with `m=2**d-1`,
  `x=(2**e*m-1)//3`, prescribed shortcut word `1 0**(e-1) 1**a`.
  Observe exactly 24 shortcut steps. Do not extend the orbit to two.
- Discriminator: does this joined high-to-low-to-high native path place
  every missing gap edge above `H=2**20`, while more than 97 percent of its
  logarithmic correction comes from odd sources below H? Check separately
  that it fails quarter alignment and has row 24/15, not 485/306.
- Exact outputs: entrance, endpoint, whole observed trajectory and parity word,
  all odd sources, sorted ranks, next-rank map, good/missing gap edges,
  rational total and selected correction products, row/root/miss data.
- Validation: native execution and formulas must agree; exact rational powers
  certify the 97 percent inequality. Report failures, do not silently change
  parameters. No sampling, seeds, installations, or external service calls.
- Limits: one trajectory, at most 24 map steps, 15 odd sources; Python standard
  library only, under 10 seconds and 128 MiB expected. Abort at 10 seconds.
- Command: `python -u check_control.py`, launched as a detached subprocess in
  this directory; stdout/stderr in `check_control.log`, streaming status and
  final compact evidence in `control.json`. Platform exec observes completion.
- Outcomes: if the claimed witness fails, correct the analytic claim before
  any use. If it passes, it refutes only low-correction-fraction localization
  with a generic native high arrival; preserve omitted target predicates and
  next test the absolute correction/long-odd-arrival conjunction analytically.

## Outcome

Completed with Python 3.12. The first detached launch did not outlive the
short platform command and produced no evidence. The same exact command was
repeated in a detached child while its parent watched for at most 10 seconds.
It completed in under one second: 24 steps, 15 odd sources, no assertion or
predicate failure. The exact low-share certificate passes; approximate share
is 0.9763791053897722 and alignment is 0.9998201073811883.
`control.json` is the complete reproducible witness. The log is routine local
execution output; no theorem relies on an unavailable local file.

## Preregistration — low-ascent arithmetic packing

Recorded 2026-11-21 before execution. This tests CH1-B's algebraic relaxation,
not actual carrier trajectories. Assume no low numerical-rank descent on the
full 306-odd-source target. Then every odd source below `H=2**20` has
next-odd valuation one, and must ascend beyond H before that valuation changes.

- Eligible population: `v=2**e*q-1 < H`, `1<=e<=20`, q positive odd,
  `v % 3 != 0`, and `2*3**(e-1)*q-1 >= H`. The last inequality is equivalent
  to strict greater-than here because H is even. This is an explicit union
  of at most 20 arithmetic progressions; no Collatz orbit search is run.
- Generate exactly the 219 least eligible values by merging the progression
  heads, skipping the excluded residue class modulo three. Retain exponent/q
  witnesses, not only the sorted values. Fixed first-87 floor: `M_B=2256663`.
- Compare the exact rational upper product
  `(1+1/(3*M_B))**87 * product(1+1/(3*v))` with
  `(1-(1-theta)/4)/theta`, `theta=3**306/2**485`.
- Also check the fixed first-record b=1 localization comparison proposed by
  the analytic attachment assistant: pure ascent requires m>=8191; with at
  most six outside odd sources below M_A, compare
  `(1+1/8191)*(1+1/(3*M_B))**87*(1+1/(3*M_A))**207*
  (1+1/(3*8191))**6`, `M_A=191069`, with the same target product.
  These are independent total bounds on different hypotheses, not multiplied.
- Limits: at most 20 progression heads, 219 selected values, under 10 seconds,
  Python standard library only; no parameter sweep, basin census, inverse tree,
  installation, or external job. Command: `python -u check_capacity.py` in
  this directory, detached child with a parent watcher as above; write
  `capacity.json` and stream `check_capacity.log`.
- If the first product is strictly smaller, retain an exact conditional
  low-rank-descent certificate for independent review. If it is not, retain
  the numerical eligible set as a relaxation witness only, then test complete
  ascent-channel costs/mergers analytically before any further computation.
  A non-firing upper bound is not an attained path. Any failed coverage or
  arithmetic assertion invalidates only that comparison and is preserved.

Outcome: completed in under one second, Python 3.12, 20 progression heads,
219 selected values (minimum 8191, maximum 110719). The packing upper bound
does not exclude: logarithm approximately 0.0010784264 exceeds the target
0.0007667773. The independent one-record-path/six-outside-source capacity
does exclude that scoped assumption: logarithm approximately 0.0007402198.
All comparisons are exact rational comparisons in `capacity.json`; decimals
are explanatory only. No native target witness was generated.

## Preregistration — complete ascent visits with a fixed truncation

Recorded before execution, 2026-11-21. This is the predeclared refinement of
the non-firing algebraic packing bound, not a new native search.

- Keep H=2**20, T=2**17, first87 source floor M_B, and 219 remaining slots.
  Generate every CH1.6-eligible start v<T from its explicit arithmetic
  progressions. For each, follow only its prescribed affine ascent until its
  first odd exit w>=H. No general Collatz step after that exit is run.
- Group options by their exact first exit w. At most one visit from each
  group can occur on a distinct path. An option with r low sources costs
  r+1 slots including w, and has upper product
  ((1+1/v)/(1+1/w))*(1+1/(3*H)). Charge the last factor to its actual exit.
- Every source outside all selected visits with start below T is >=T.
  Use A_T for all remaining slots. Thus a rational multiple-choice dynamic
  program maximizes the product over options/group, total cost<=219,
  including the untouched floor A_MB**87. Preserve all options, DP optima,
  and the selected relaxation choices. No joining or attainment is claimed.
- Fixed constants only. Expected fewer than 1000 starts, 20 affine steps per
  start, 220 DP states, under 30 seconds and 256 MiB. No parameter sweep,
  dependency installation, basin/inverse-tree enumeration, or external job.
- Command: `python -u check_channels.py` in this directory, detached child
  with a watcher of at most 30 seconds; output `channels.json` and streaming
  `check_channels.log`. Write generation and DP checkpoints to preserve a
  failure or partial result. Stop if fixed limits fail.
- Strict upper product below target yields a candidate conditional descent
  theorem, pending independent reproduction. Otherwise preserve the complete
  ascent relaxation and exact remaining joining freedom; do not claim a
  target survivor or launch an unrestricted follow-up search.

Outcome: completed, 325 eligible starts below T and 9 profitable exit groups.
The exact optimum uses 95 slots, leaving 124 baseline slots. Its logarithmic
capacity is approximately 0.000718486763, strictly below the required
0.000766777298. Runtime was 0.027 seconds with standard Python 3.12.
The 220-state program is not needed in the final proof: dropping its cost
restriction and taking each profitable exit group's best option gives the
same bound. The full 325-option exploration is in `channels.json`; the
following compact analytic certificate supersedes the DP as the proof route.

## Fixed certificate reduction and independent validation

This is reproduction/simplification of the preceding fixed-domain evidence,
not an expanded research search. For a first exit after r low sources, write
v+1=2**(r+1)*s. First-exit inequalities give 6<=r<=12 for v<T. A profitable
score, via Bernoulli's inequality, requires
v < (1-(2/3)**r)*(3*H+1)/(8*r+7). Retain the 15 possible options and their
9 exits. In each exit group the earliest start maximizes the score. Their
costs sum to95. The resulting upper bound has124 A_T fillers and9 A_H exits.

The compact certificate checks the exact small rational sum
87/(3*M_B)+124/(3*T)+9/(3*H)+sum(1/v for the nine starts) < 1/1333,
and the exact row comparison theta<999/1000. Standard logarithm inequalities
then prove the capacity is below target without floating point or a DP.

Independent read-only reviewer validation is authorized on this same fixed
domain: directly inspect odd v<T (at most65536 candidates), derive ascent
eligibility from v2(v+1), and compute prescribed affine ascents only for the
325 eligible starts, stopping atH. No general continuation beyondH.
Compare per-exit maxima and the exact capacity with a separately written
checker, retaining `independent_check.py` and `independent_check.json`.
Limit10seconds, standard library only; no install or external job. This is
independent numerical evidence validation, not proof co-development.

Validation outcome: passed. The separate direct odd-start checker inspected
65536 odd candidates, independently found325 eligible starts,15 positive
options and9 exits, and reproduced the capacity and simple rational bound.
It also checked the exact fixed comparison
`U-1 < (47/50)*(L-1)/L` for the general discounted bad-source mass consumer.
The reviewer accepted packet coverage without the no-low-descent assumption;
mass is located at the small bad sources, not necessarily at their reset
peaks or rank-descent endpoints. See independent_check.py/.json.

## Fixed refinement — reuse the inherited smaller recovery threshold

Recorded before its arithmetic check, 2026-11-21. The mathematical premise
is the existing M_A=191069/240-step recovery bound, together with m>3**6.
It implies any actual source below M_A has at most146 odd sources in its
complete future to two. Therefore the first160 original odd sources are at
least M_A; the first87 retain the stronger M_B floor. This changes no ascent
population, exit groups, or candidate generation.

Recompute only the fixed rational capacity
`U_star=U*(A_MA/A_T)**73`, replacing73 of the124 T-fillers by M_A-fillers.
Check the single preregistered inequality
`U_star-1 < (87/100)*(L-1)/L`, which would prove more than13percent of total
log correction at B_W after baseline discount. Retain the exact product and
comparison in independent_check.json; the independent reviewer may append
the same arithmetic to its existing checker. Standard library only, under
10seconds; no additional population, parameter sweep, or orbit continuation.
The final assembled proof should also be reviewed at its exact local hash.

Outcome: passed. The independent fixed comparison gives
log(U_star) approximately0.0006601919311782063, below log(L) approximately
0.000766777298444345, and proves the preregistered13percent mass bound.
The same325/15/9 population is retained. Independent checker SHA-256:
f82f86730af101927199d34787343756afef2305dcb92087390bc097e3afbfb1.

## Preregistration — one low reset attached to a fixed good entrance

The complete reset-packet formula gives the next concrete discriminator:
can ONE native low-reset packet restore the strengthened scalar capacity
when its destination is an actually specified good packet entrance?

- Population: only the nine good-start representatives in CH1.18. For each
  destination w, consider d=2,...,8 and p=(2**d*w-1)/3. Retain only integral
  odd3-unit p<H with exact valuation d. Larger d cannot give p<H because
  w>=8191 and2**9*8191>3*H+1.
- Reverse only the affine valuation-one map u=(2*v-1)/3 while u is a
  positive odd3-unit satisfying5*u>3908 (the imported minimum floor).
  This is a single deterministic ascent-chain calculation, at most20
  iterations per(p,w), not a branching inverse-tree or basin search.
  Among allowed starts b<T choose the earliest; each additional such source
  increases the packet's baseline-adjusted score. Retain the full list of
  odd sources b,...,p, exact reset destination w, valuation d, parity word,
  and source/shortcut counts. The destination w is excluded from the bad
  packet and counted once as the selected good packet's first source.
- Compare each exact reset score R=C_reset/A_T**(r+1) using
  C_reset=(b+1)*(3*p+1)/(3*b*(p+1)) against L/U_star. Keep the existing nine
  good packets, replace the extra bad-source slots from the51 T-fillers,
  and do not claim the other eight high joins or the target word exist.
- A score restoring scalar capacity gives a separately native attached
  control for the next missing global joining premise. Failure only excludes
  these nine destinations within the fixed relaxation, not all one-reset
  trajectories. Neither outcome licenses an enlarged search.
- Limits:63 candidate(p,w) pairs,20 deterministic reverse steps each,
  standard library, under10seconds. Command:python -u check_reset_attachment.py
  in this directory, with a watcher at most10seconds; retain
  reset_attachment.json. No general post-exit continuation or new census.

Outcome: completed in0.015seconds. All63fixedpairs were checked;10 supplied
native attachments and none restored the refined scalarcapacity. Strongest:
12943,19415,29123,43685,65528,32764,16382,8191, followed by the prescribed
12-step ascent to1062881. The19-step joinedfragment has16odd sources before
the exit and minimum8191. Its reset logscore is approximately0.000051825807236,
below the required0.000106585367266. Every comparison is exact rational.
All candidate dispositions, words, horizons and omitted target conditions
are retained in reset_attachment.json. This closes only the prescribed
nine-destination one-reset repair class, not arbitrary one-reset paths.
No expansion followed the negative outcome. Author/coauthor check; main
packet proofs have separate independent semantic review as recorded in work.

## Completion receipt

All preregistered computations for this research push completed. No partial
or lost run remains. The work file records the independent proof revisions,
the source-floor prior uptake, and the exact next scientific question.
The published return is frozen; further work belongs in a successor file.
