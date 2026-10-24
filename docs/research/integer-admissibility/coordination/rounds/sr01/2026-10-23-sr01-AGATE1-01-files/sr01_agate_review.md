# Independent review of AGATE1/01

Reviewer: internal noncoauthor agent /root/independent_review.
Reviewed: 2026-10-23 (America/Los_Angeles).
Disposition: **ACCEPT the scoped analytic statements and finite certificate;
RESTRICT the explanatory claim about the last two witnesses.**
This reviewer did not supply P1, P2, the producer, or the rational control.
No remote writes, larger search, factorization campaign, external model call,
or Lean check occurred.

## Objects and exact evidence

Read AGATE1/01 Entry 1, the preregistered run record, producer source,
all 192 saved traces and the saved summary/control. Replayed precisely the
same carrier through 65 shortcut steps, using odd-accelerated blocks rather
than importing the producer's step routine. Independently accumulated the
odd product as exact rational factors and reconstructed the rational control
from its closed-form states. Also checked every stored first-failure index,
failure comparison, same-row affine root and aggregate checkpoint.

| Artifact | SHA-256 reviewed |
|---|---|
| prefix_compare.py | f3983bd40ebd75334e5be6a38ab390c7a099a3d07a7d1aa33617ee97646af0ee |
| prefixes.jsonl | 17b4fa02c325e3d6ec1612de1d73d5926dce92fcde4c16409dad398c2c96bd69 |
| summary.json | 1b404a0a59d6b7adcd8f5d25c17574dc46da6c0387a23e354458c1887ff41c10 |

Independent verifier: sr01_agate_verify.py.
Machine-readable receipt: sr01_agate_verification.json.
The verifier takes the artifact directory as its first positional argument
and optionally --output PATH. It reads the evidence without changing it.

## A. P1 partial product budget — ACCEPT

For any finite actual positive trajectory, multiplication of the branch
ratios gives exactly

```math
\frac{2^jx_j}{3^{s_j}m}
=\prod_{\substack{0\le i<j\\x_i\ \mathrm{odd}}}
\left(1+\frac1{3x_i}\right).
```

For a target return of length n and odd count u, every missing odd factor
is strictly greater than one. Thus the partial product must be strictly
below 2^n/3^u while s_j<u, and equal to that value when s_j=u.
This holds for 0<=j<=n without a minimum or distinctness hypothesis.
The source relationship is correctly described as a corollary of the
exact product and affine contraction, not a new independent obstruction.

Editorial clarification only: explicitly write 0<=j<=n when presenting
the generic prefix theorem.

## B. P2 return lattice and denominator — ACCEPT

The exact finite itinerary identity is
2^n y=3^u m+rho(w). Hence
D(X_0(w)-m)=2^n(y-m).
Since D is odd, gcd(D,rho(w))=gcd(D,y-m), proving the claimed reduced
denominator and the nonzero-defect separation 2^n/D.

The whole-word hypothesis in the numerical-separation conclusion is
essential and is explicitly retained. Denominator one does not identify an
arbitrary integer in the parity cylinder with its fixed point. No prime-D
assumption is hidden in this calculation.

## C. Carrier and finite exclusion — ACCEPT, within its declared scope

Independent coverage reasoning:

1. A least-period positive cycle has distinct states; its minimum m>1 is odd.
2. Sorting its u odd integer states gives x_(q)>=m+2q.
3. The exact product, log(1+y)<y, and the convex reciprocal midpoint bound
   give Lambda^6 < 1+2u/(m-1), exactly the standalone AOP-R2 reduction.
4. Exact rational arithmetic places
   1+82/((2^65/3^41)^6-1) strictly between 1152 and 1153.
5. If the minimum's odd-accelerated outgoing exponent were at least two,
   its next odd state would be at most (3m+1)/4<m. Therefore m=3 mod4.
6. An odd cycle value is not divisible by 3 because its odd predecessor
   satisfies 2^e y=3x+1. Thus m=7 or 11 mod12.

The two progressions 12k+7 and 12k+11, 0<=k<96, give exactly 192 starts.
The saved trace file contains each once, in the declared order.
Neither the proof nor replay uses a known basin or an imported period or
local-minimum-count floor.

The independent replay found:

| Certificate class | Count | Latest first failure |
|---|---:|---:|
| Strict product overshoot while s_j<41 | 190 | 51 |
| Strict product undershoot once s_j=41 | 2 | 60 |

The second class is exactly m=703 and1055. Their step 60 states are 22295
and 33443 respectively. Every carrier start fails a necessary target-return
condition by step 60, so the finite certificate excludes the exact positive
least-period-(65,41) target after the carrier reduction.
The producer's complete acceptance predicate also has zero hits.

This is a fixed-row computation-backed exclusion. The prefix implication
is parameterized; the complete coverage of its rejection witnesses was
verified only on this one row. Canonical promotion remains separate.

## D. Strongest-baseline correction — RESTRICT

The last two starts have consumed all 41 permitted odd inputs at step 60,
and both current states are already odd. Therefore the permitted suffix
would have to be all even while its very first input is known to be odd.

A parity-budget test that inspects the current state's parity rejects
both at the same step 60. The saved prefix-count-only test records failure
at step 61 because it increments the odd count on processing that state.
Thus the apparent one-step product advantage on these two survivors is a
choice of accounting/observation convention. It is not evidence of an
independent final obstruction or of a general product advantage over
fully used parity information.

The exact recorded comparison remains correct: product is strictly first
relative to the producer's stated minimum and prefix-count tests for 18
starts. Sixteen of these are genuine early product overshoots. The two
exhausted-budget cases are absorbed by the current-state parity refinement.
This distinction should be preserved in the lead's explanatory conclusion.

## E. One-run rational control — ACCEPT as a scoped control

For w=1^u0^z, direct composition gives

```math
X=\frac{3^u-2^u}{2^{u+z}-3^u},\qquad
X+1=\frac{2^u(2^z-1)}{2^{u+z}-3^u}.
```

At u=41,z=24 the exact reduced root is

```math
\frac{36472994178147530851}{420491770248316829},
\qquad 86<X<87.
```

The independent fixed-control check confirms:

- positive closure, correct native rational parities and least period 65;
- unique minimum X and all 65 displayed states distinct;
- exact target product and numerical odd-state spacing stronger than 43;
- reduced denominator D, with no use of a primality assertion;
- X=11 mod12 in the localization where denominator is invertible modulo12.

Analytically, the first u odd states are
X_t=(3/2)^t(X+1)-1, and the following z states are 2^(z-j)X.
The formula for X+1 gives nu_2(X+1)=41, so the stated odd run and then
24 even steps are native rather than imposed branches.
Any smaller return period would repeat the parity word, forcing a repetition
count dividing both 65 and 41; coprimality rules that out.

For an integer starting with r odd shortcut steps, 2^r divides m+1.
Thus the first 11 odd bits alone require m>=2047>1152. The rational
control cannot attach to the integer-minimum carrier even though it
satisfies its numerical ceiling and strong numerical spacing.
Equivalently, integrality in the one-run family requires D to divide
2^z-1; here D>2^24-1.

This control neither belongs to the192-integer carrier nor parameterizes
all target words. It does not show that every rational survivor fails
by the same short entrance-cylinder obstruction.

## Reproducibility and residual limitations

No mathematical or saved-evidence defect was found in the reviewed objects.
The producer deliberately opens output files exclusively, so replaying it
in the already populated artifact directory fails safely. Document either
copying the producer to a fresh output directory or using the independent
read-only verifier. The latter has successfully checked all 192 records.

The source claim of 12,480 branch evaluations describes the integer carrier;
the separate 65-step rational fixed control should remain separately counted.
There was no Lean compilation or formal proof check. External novelty was
not assessed. The reviewed work note still has its pre-experiment active
header; subsequent outcome text should retain the distinctions above.
