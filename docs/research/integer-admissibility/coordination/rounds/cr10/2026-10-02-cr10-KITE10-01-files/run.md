# KITE10 PI/R0 bounded exact check — preregistration

Owner: KITE10. Prepared 2026-10-02, before mathematical execution.
Authority: explicit CR10 r2 invocation and its portable connected-researcher tier.
Purpose: discriminate the K1–K3 plateau/smooth-content connector from rational
legal controls; test whether early/late repair survives it but fails a stronger
original-state factor-distinctness condition. This is not a zero census or E1.

## Fixed domain and predicates

Rows `(n,u)`: `(13,8),(21,13),(27,17),(46,29),(485,306)` only.
1. For each row and odd-transition depth `1..min(12,u-1)`, enumerate its `u`
   mechanical gap factors. Verify at most `k+1` factors and physical length
   at least `floor(kn/u)`.
2. On each row use the single all-ambient-bottom profile `L_t=a_(t-1)` for
   `1<=t<u`, `L_0=L_u=0`. On `(485,306)` also use the central-bottom restriction
   `ceil(u/3)<=t<=floor(2u/3)`. Verify legality, positive rational cyclic
   states, distinctness, the exact cell-gcd formula, and K1/K3 predicates.
3. For the four small all-bottom profiles only (at most 16 cells), enumerate
   every nonempty upper filter, which is every subset of that antichain.
   Record any neutral witness or the complete finite nonneutral audit digest.
   This is the whole lattice of each specified parent, not the full row fiber.
   No neutral enumeration for either `(485,306)` profile.
4. Record gap-factor count at depth chosen so `2^floor(kn/u)>=4M`, where
   `M=2u*2^n/(3D)>C` is an exact rational upper envelope. This tests the
   proposed H=1 factor-distinctness refinement; its analytic proof/status
   will be written separately. A rational control need not satisfy it.

Use integers/Fraction only. `C=2/(2^(n/u)-3)<M` follows by summing the
geometric progression for `q=2^(n/u)/3>1`: `q-1>(q^u-1)/(u q^u)`.
Thus a violation using M also violates the corresponding C-based restriction;
a pass using M alone does not certify a C-based pass. No randomness/seeds.
No basin, actual integer closure, ancestor population or saturation is supplied
by the rational controls; record those omissions explicitly.

## Numeric execution ceilings and preservation

One Python process; standard library only; no dependencies, network, paid calls,
parallelism, or external job. Available host: local Linux CPython, checked without
research execution. Ceilings: **80,000** counted candidate visits total;
**306** odd phases; **178** instantiated cells per profile; **16** cells for
subset enumeration; **24** odd transitions per factor; **8192** bits per
reported rational numerator/denominator; **20 CPU seconds**, **25 wall seconds**,
**256 MiB address space**, **1 MiB** output budget. No expanded rerun or silent
split if capped. The file renderer/shell is not part of mathematical search.

Code: `check.py`, published before launch. Invocation from this directory:
`python check.py evidence`. The model's local matching scratch path is
`/mnt/data/kite10-201c4bdd/files/`.

Preserve `evidence/checkpoint.json` each 10,000 visits and after each fixture,
`evidence/failure.json` on an exception, and final `evidence/results.json`.
Final code SHA-256 and environment appear in the output. Publish the code,
preregistration, final result or failure, and interpretation in owned CR10 paths.
No process continues after return. Tool-level execution timeout is 30 seconds.

## Outcome routing

A factor/gcd/legality identity failure stops dependent claims for correction.
A zero root in a fixture requires direct revalidation; never infer a new cycle
from a decoder bug. Central rational plateau violation is a scoped control,
not a counterexample to K1. A neutral all-bottom filter is preserved exactly;
no neutral filters after complete enumeration yields a finite full-lattice
control only. Surviving K1/K3 plus failed H=1 distinctness motivates the next
original-state refinement, not a claim that all prior restrictions were passed.
If all these tests are prior-dominated, retain that disposition and pursue
local necessity/strongest-prior comparison rather than a deeper census.
