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

Outcome: pending execution.
