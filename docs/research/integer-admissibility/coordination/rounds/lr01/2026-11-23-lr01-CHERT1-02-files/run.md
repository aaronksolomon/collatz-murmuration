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
