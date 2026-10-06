# Narrow prior comparison for OTTER12 local-shadow candidates LS1–LS2

Date: 2026-10-06 (America/Los_Angeles).
Role: internal source-check helper; no researcher reservation or remote writes.
Candidate source: `/workspace/scratch/1d32c8145f54/otter12-independent-local-shadow.md`.
Candidate SHA-256 at inspection:
`8309c15775bb97883c80d561c4809c8c2236674323f670909dc773a2e7422118`.
Repository source cutoff: `f87498fc30bc5911065c4db671a3382b23f737cc`.
Method: targeted inspection of XRS-R18, XRS-R21 and EIS-R3; no research computation.

## Disposition

**None of the three requested priors subsumes LS1 or LS2 as stated.** This is a
narrow comparison, not a repository-wide or external novelty claim, and not a
complete independent audit of the LS construction.

The difference to preserve is one positive rational cycle simultaneously
realizing the prescribed anchored finite residue/genealogy, arbitrarily large
states and near-critical multiplier, while retaining an explicit prime in its
common denominator. The three inspected theorems establish different bounded
method restrictions, and do not produce that same-cycle construction.

## Exact source 1: XRS-R18

Path:
`docs/research/integer-admissibility/certificate-closure/cross-row-structure/results/cross-row-structure-results.md`.
Blob: `00abffb8376c2c05519a6572628f63df29a11d6a`.
Section: **XRS-R18. Fixed Bézout-Ray Rational Evaluation And Core Capacity**,
including R18a, R18b and R18c.

### Actual theorem

It fixes positive integers `a,b` and coprime positive rows satisfying

```math
aU_j-bZ_j=1,\qquad \lambda_3-1<a/b<1.
```

With `s=2^(a+b)`, `q=3^b` and `theta=q/s`, the inverse canonical Knight unit
satisfies `alpha_j=theta mod D_j` (R18.4). For a signed polynomial of exponent
span `ell`, clearing the denominator produces the nonzero integer

```math
0<|\operatorname{RayInt}_{a,b}(P)|<s^\ell/(1-\theta).
```

Vanishing modulo the full determinant implies

```math
D_j\mid\operatorname{RayInt}_{a,b}(P),\qquad
\ell>\log_2(D_j(1-\theta))/(a+b).
```

R18b derives collision-span injectivity for legal ideals. R18c gives the exact
fixed-core determinant gcd and excludes fixed or sublinear-degree moving flat
cores on the ray. Its explicit scope statement is:

> XRS-R18c closes the fixed-ray fixed-core branch and excludes
> sublinear-degree moving cores on that ray. It does not control row-scale
> moving cores, arbitrary nonlinear row families, or the synchronization of
> all prime-power factors of one determinant.

### Comparison with LS1–LS2

Here "rational evaluation" means evaluation of the Knight-unit polynomial at
`theta=q/s`, followed by reduction modulo `D`. It is not a theorem constructing
rational odd-Collatz cycles.

The row geometry also differs. On an unbounded fixed ray,
`N_j/U_j -> 1+a/b > lambda_3`, so `log2(2^N_j/3^U_j)` grows linearly with `U_j`.
LS1's unbounded positive controls instead require a multiplier arbitrarily
close to one. R18 does not prescribe an anchored root residue, attach a finite
integer exponent neighborhood to one rational cycle, or preserve an invisible
denominator prime.

**Disposition: not absorbed; distinct object, row regime and information budget.**
R18 remains relevant if a later LS claim asserts coverage of fixed-ray flat-core
tests or simultaneous determinant-factor synchronization; LS currently makes
neither claim.

## Exact source 2: XRS-R21

Same path and blob as XRS-R18.
Section: **XRS-R21. Unbounded Two-Phase Backward-Trace Multiplicity**.

### Actual theorem

For a two-phase temporal suffix with endpoint heights `(h,0)` and mechanical
increments `a_s,a_(s+1)`, set

```math
Q_h=\lfloor(h+a_s)/6\rfloor,\qquad
N=2+a_s+a_{s+1}+h.
```

The choices `L_(s+1)=6q`, `0<=q<=Q_h`, give legal suffixes with distinct integer
numerators

```math
\rho(V_q)=3+2^{1+a_s+h-6q},
```

all congruent modulo nine. For every integer target satisfying

```math
x2^N\equiv3+2^{1+a_s+h}\pmod9,
```

the exact backward trace has size at least `floor((h+a_s)/6)+1` (R21.6).
The family `(n,u,z)=(2H+5,H+3,H+2)` embeds these suffixes in legal bridges and
makes the multiplicity unbounded.

The source declares at the outset:

> No zero-fiber activation or multiseam compatibility is claimed.

Its final discussion is equally explicit:

> It does not show that the congruence class (XRS-R21.5) is reached by a
> hypothetical integral cycle at the seam, or that aliases can satisfy the
> simultaneous cyclic constraints at several seams.

### Comparison with LS1–LS2

R21 is an exact local ambiguity theorem, even on globally attainable legal
seams. It does not close those aliases into one positive rational cycle and
does not retain a prescribed anchored finite neighborhood on such a cycle.
Its embedded family also has `n/u -> 2`, rather than a near-critical multiplier.

LS1's claimed gain is the simultaneous positive rational-cycle realization,
large common state floor, near-criticality, prescribed fixed modulus and
explicit common denominator prime. That is precisely a coupling the R21 source
does not assert. Conversely, LS1 does not fix R21's particular canonical seam
height, row family or trace channel, so it should not be called a strengthening
of every R21 statement without a proved map.

**Disposition: not absorbed; different local-versus-cyclic assertion.**

## Exact source 3: EIS-R3

Path:
`docs/research/integer-admissibility/certificate-closure/endpoint-image-tractability/results/endpoint-image-results.md`.
Blob: `e1a5c59574be58ec8a1d261ba1de956274583805`.
Section: **EIS-R3. Translation-Blindness Of Unanchored Fiber Data**.

### Actual theorem

For any map from a finite set to a finite cyclic group, translation of the
output preserves pairwise difference data, collision moments, Fourier
magnitudes, support size, entropy and the multiset of fiber cardinalities.
Even all collision moments identify only the multiset of fiber sizes, not the
fiber labelled zero. Its exact scope note is:

> An anchored statistic involving the actual zero label may still be
> target-sensitive. This result excludes only a zero-specific conclusion
> from unanchored fiber data alone.

### Comparison with LS1–LS2

LS1 explicitly anchors a root congruence to `r mod Q`; it does not discard
the output label or rely on a translation-invariant statistic. Its control
has a complete rational cyclic recurrence with prescribed local exponent
data. EIS-R3 supplies no such realizability theorem, positivity or multiplier
control, or denominator-prime construction.

**Disposition: not absorbed.** EIS-R3 cannot justify a claim that all local or
anchored data are blind to integrality. LS1's own fixed-modulus quantifiers must
carry that claim, at their explicitly delimited rational-relaxation scope.

## LS2 and the remaining comparison boundary

None of these three sources provides the binary run corollary: arbitrarily
many maximal runs of both exponents in a least-period positive rational cycle
while retaining the other LS1 conclusions. The fixed run-count firewall is
therefore not absorbed by these sources either.

This does not establish that LS2 satisfies every hypothesis associated with
CRF-R65 or every genuine-target necessity. The candidate already correctly
distinguishes a fixed run-count requirement from the complete source premises.

## Suggested precise novelty wording

Relative to XRS-R18, XRS-R21 and EIS-R3, the candidate adds a same-cycle positive
rational realization of anchored finite modular and finite genealogy data,
with an arbitrary state floor and near-critical multiplier, and an explicit
unobserved denominator prime. The comparison is limited to those three priors;
broader rational-cycle shadowing literature and other repository constructions
have not been audited here.

No full-integrality survivor, generic proof-complexity lower bound, adaptive
determinant-prime invisibility theorem, or retained canonical-root packet has
been established by this source comparison.
