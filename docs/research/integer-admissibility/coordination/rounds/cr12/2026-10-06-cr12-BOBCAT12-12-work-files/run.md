# BOBCAT12 / 12 bounded exact arithmetic preregistration

Status: preregistered before execution.

## Purpose

Test BOBCAT12-C34's rational-rotation collision criterion for the five exact
early far-return rungs.  This supports the active CR12/FR02 fixed-row
discriminator; it is not a cycle enumeration or a search for Collatz orbits.

## Domain

Exactly:

- rung index `m = 1..5` with
  `(T,E) = (94,149),(147,233),(200,317),(253,401),(306,485)`;
- `h = 0..6`;
- `r = 1..47`;
- only triples satisfying BOBCAT12/11's no-wrap sufficient threshold:
  - m=1: `r >= h+4`;
  - m=2: `r >= h+5`;
  - m=3,4,5: `r >= h+6`.

No other rows, periods, roots, words or cycles will be scanned.

## Exact quantities and predicate

For each rung:

[
H=2^E-3^T,qquad eta=H/2^E.
]

For each ((m,h,r)):

[
N=leftlceilrac{m+1}{300}2^{h+74-r}ightceil,
qquad
arepsilon=c_m2^{h-r-2}.
]

Compute the exact continued fraction of (H/2^E).  Using the standard
best-approximation-of-second-kind property, identify the record value

[
mu(N)=min_{1le qle N}|qeta|.
]

Compare (mu(N)) to (arepsilon) with integer arithmetic only.  Record
whether (mu(N)gearepsilon), in which case C34 proves at most one passing
renewal state in the declared window.

Also record the largest (r)-threshold for each ((m,h)) beyond which the
collision-free conclusion holds, if monotone in the checked table.  If it is
not monotone, record the exact exceptional triples rather than smoothing them.

## Method / command

Local Python 3 standard-library integer arithmetic only:

1. Euclidean algorithm / exact continued fraction for five rational numbers;
2. exact convergent numerators and denominators;
3. binary search or linear walk over the short convergent list to obtain the
   last denominator not exceeding each (N);
4. exact comparison of the convergent residual
   `abs(q*H - p*2**E)` with
   `c_m * 2**(E+h-r-2)`.

The computation will not iterate over all (qle N), enumerate exponent
words, enumerate states, call the network, install packages, or launch an
external/paid job.

## Numerical limits

- 5 rational inputs;
- 7 heights;
- 47 renewal lengths;
- at most 1,645 parameter triples before the no-wrap filter;
- integer bit length at most 486 bits for the source rationals;
- at most the Euclidean-algorithm length of each rational's continued
  fraction; no open-ended loop.

## Checkpoints / stopping rules

1. Verify each (H) is positive and odd.
2. Reconstruct each rational exactly from its continued fraction/convergents.
3. Verify convergent denominators increase and terminate at (2^E).
4. For small (Nle10000) arising in the table, cross-check the claimed
   record minimum by direct exact residue scan; stop on any mismatch.
5. Stop and publish an error boundary if the analytic index-span formula or
   no-wrap domain differs from BOBCAT12/12.
6. Append exact outcomes and a compact threshold table here before using any
   numerical conclusion in a later theorem.

Environment: local Python 3, standard library only.
