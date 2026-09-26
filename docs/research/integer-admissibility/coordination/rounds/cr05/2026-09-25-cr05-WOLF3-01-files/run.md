# WOLF3/01 — bounded exact interface audit

Created: 2026-09-25 22:24 -07:00 (America/Los_Angeles).  
Owner: WOLF3; parent: [WOLF3/01](../2026-09-25-cr05-WOLF3-01-work.md).  
Status: preregistered; no mathematical execution yet. This is a finite audit, not a new carrier or a survivor search.

## Question and source pins

Test finite instances of the author-proved HC1 composition/cylinder and unequal-height cancellation interfaces, the HC2 histogram translation interface, and an independent sharpening of BEAR2/01 BF3's shielding count. Mathematical sources: WOLF3/01 blob `a624f7615c8750189232acb3c5e59623e7fe292e`; BEAR2/01 blob `b418c99bd7bc6efc89d2fa63563ba3ed1e9c5ca9`; canonical R1/RR-R48/RR-R49 baseline `3f09e84da43121ac087f819c1a263f63df805fa4`.

These tests do not certify R1 admission, the existence or nonexistence of a cycle, the full unbounded implications, or independent semantic review of my own claims.

## Predicates and finite domain

1. Enumerate every positive exponent word of length q in 1..5 with total E <= 12. Check the positive-composition total against `binomial(12,q)`. Compute the affine numerator and the exact entrance class modulo `2^(E+1)` with an odd terminal state. Check three positive representatives of that class by the accelerated integer recurrence, exact valuations, and the affine identity. Verify the weaker entrance congruence modulo `2^E` used in HC1.
2. For every core row u in 2..17, 0 < z < u, gcd(u,z)=1, and `2^(u+z)-3^u > 1`, and every q in 1..u-1, check mechanical floor/ceiling increments at every cyclic start, including seam crossings. For that floor/ceiling pair, enumerate two entrance heights and two endpoint heights in 0..3. When the two resulting totals E agree, verify `E >= floor(lambda*q) + max(entrance heights) - max(endpoint heights)`. This tests unequal-height cancellation without assuming two unrelated roots share a source.
3. For lengths u in 2..5, every height word over {0,1,2}, every subset of original positions, q in 1..u-1 and cutoffs h,H in 0..2, verify that at most the full histogram tail T_H of the selected low starts end above H under the cyclic translation. This is an abstract counting check, not a legal-source enumeration.
4. Enumerate all cyclic rise-spacing lists of length k in 1..5 with spacings in {2,3,4,5,6,7} and all bases zero; additionally all binary base assignments for k in 1..3. For q in 1..min(12,u-1), classify regular links exactly by BF-D1. Independently count surviving original rise starts and their first exceptional-link charges. Check BF3 and the sharpened per-link bound `ceil(q/3)`. Check the exact shield sum equals the excluded count. No statement of mechanical legality or R1 survival is intended.

## Command, environment, limits and checkpoints

Environment: supplied local container, Python 3 standard library only; exact integers throughout; no network, packages or external job. Intended command from this artifact directory:

```text
python code/check_capacity_interfaces.py > outcomes/capacity-audit.json
```

Stop on the first assertion failure, or after all four declared finite domains finish; no adaptive domain enlargement. Operational stop limit: 30 seconds, 256 MB intended memory ceiling, no more than ten million assertion/test iterations. Each completed section prints a JSON checkpoint to stderr and records exact counters; the final stdout is compact JSON. Code is to be preserved before execution. On a timeout or failure, retain completed-section counts and report the terminal condition rather than claiming completion. No search continuation is authorized by this preregistration.

## Intended artifacts and interpretation

- `code/check_capacity_interfaces.py`: self-contained checker.
- `outcomes/capacity-audit.json`: counts and terminal result; append hashes and execution details here after the run.

Passing is finite supporting evidence for interfaces only. The unbounded claims still require their written proofs and an independent review. This run does not estimate how often a useful histogram/root-scale regime occurs.
