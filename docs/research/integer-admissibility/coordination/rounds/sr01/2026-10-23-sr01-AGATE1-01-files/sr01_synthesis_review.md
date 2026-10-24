# Independent SR01 synthesis review

Reviewer: /root/independent_review; noncoauthor of the ONYX/TOPAZ arguments,
the assembled certificate, and AGATE1 Entry 7.
Reviewed: 2026-10-23 (America/Los_Angeles).
Disposition: **ACCEPT the primary 28-step canonical-prefix certificate,
the secondary 45-step two-mechanism certificate, and Entry 7's synthesis.**

## Exact review scope and sources

- ONYX1/01 Sections 3.1--3.4 at Git blob
  b62ea184e851bda89049a07c6a93de527a0ebc34: canonical prefix hull,
  attained rational endpoint proof, 28-step claim, and absorption comparisons.
- ONYX1/01 Entry 2 at blob
  5c18556f387894280e2954ca37c2f370c124f6fd: minimum-only completion cap.
- TOPAZ1/01 at blobs f24abdb42fca7d802a8db19aff9706c5b8713e52 and
  3f2d00e3250de097cd82848cd4f83f2308b52810: minimum-root theorem,
  attained bounds, 130-start carrier and the later control/alias exposition.
- AGATE1/01 Entry 7 at published blob
  4f9c0d563ee286af738cb6d4151f355cc8e0a75d. Its bytes match the locally
  reviewed Entry 7.
- assemble_certificate.py, minimal-certificate.csv, minimal-summary.json,
  the already independently validated prefixes.jsonl, and the independently
  validated boundary-witnesses.jsonl.

The checker generated no trajectories. It used saved states only:
at most the first 29 states per original carrier start for the primary
certificate, and through each supplied witness, at most boundary 45, for
the alternate certificate. No larger row, word search, external model,
installation or Lean check occurred.

This review does not certify ONYX Section 3.5's separate 68-rule compression
counts, which are unnecessary to the present synthesis.

## 1. Canonical minimum rooting — ACCEPT

The fixed arithmetic checks

```math
2^{19}<3^{12},\qquad 3^{41}<2^{65},\qquad
12\cdot65-19\cdot41=1
```

are exact. For a positive cyclic profile rooted at a numerical minimum,
the returning complementary suffix of a proper prefix has slope less than
one: its endpoint is the minimum, its starting value is no smaller, its
affine offset is nonnegative, and a nonempty power-of-two/power-of-three
ratio cannot equal one.

For prefix counts (j,a) and complementary counts (65-j,41-a), this yields
12(65-j)-19(41-a)>0. The total determinant-one identity then forces
12j-19a<=0. In particular the displayed odd positions satisfy
j_t<=b_t=floor(65t/41).

There is no silent identification of an arbitrary root with the minimum.
The centered physical walk has a unique maximum because gcd(65,41)=1.
Every numerical minimum must be this maximum-walk root. Conversely, a
positive rational periodic profile displayed at its unique canonical maximum
is displayed at its numerical minimum, since some numerical minimum exists
and must occupy that same unique root.

## 2. Exact canonical-prefix interval hull — ACCEPT

For a prescribed feasible prefix W of length j and weight a, put v=41-a.
The observed odd positions must satisfy the canonical upper bounds, the
remaining count must fit, and j<=b_a when v>0.

The remaining one-positions have lower bounds j+(t-a) and upper bounds b_t.
Both full extreme choices are strictly increasing and compatible with the
prefix. The point requiring care is feasibility of the lower extreme:
b_t-b_a>=t-a and j<=b_a imply j+(t-a)<=b_t for every remaining t.
Thus both extrema are attained by actual full words in the declared
canonical word family.

Their suffix numerators are exactly

```math
\ell_W=3^v-2^v,\qquad
h_W=\sum_{t=a}^{40}3^{40-t}2^{b_t-j}.
```

Every such word has a positive rational periodic profile; the preceding
minimum-root theorem identifies the displayed canonical root with its
numerical minimum. Consequently the affine root endpoints Lo(W), Hi(W)
are attained by positive rational minima. No claim that every interior
point is attained is needed or made.

For an actual integer prefix ending at x_j, target closure therefore
necessarily satisfies

```math
\ell_W\le2^{65-j}m-3^v x_j\le h_W.
```

For v=0 both endpoints are zero. A prefix outside the feasible geometry
is already excluded; the endpoint construction is asserted only for a
feasible prefix. The source and synthesis preserve this condition.

## 3. Primary finite certificate — independently reproduced

The independent code sums the extreme one-position contributions directly.
It does not import ONYX's or AGATE1's producer. For each of the 192 saved
starts, it inspects boundaries 0 through 28 until either prefix geometry
or interval membership fails.

**All 192 reject by boundary 28; the unique last first failure is 223.**
Boundary zero rejects exactly 62 starts, leaving precisely the independently
proved 130-start carrier.

| Minimum | Boundary | Odd count | Current state | Exact comparison |
|---:|---:|---:|---:|---|
| 1055 | 0 | 0 | 1055 | 443618817611974254595 > 364625035073295549935 |
| 703 | 15 | 13 | 34262 | 7702971418490890 > 7475922081024736 |
| 671 | 27 | 19 | 5831 | 1460116979345 > 1452771370984 |
| 223 | 28 | 18 | 325 | 52353505481 < 94134790219 |

The first three are upper-bound misses; the last is a lower-bound miss.
The checker records every rejection through the saved prefix data, not
merely these illustrative rows.

This is a complete fixed-row finite certificate conditional on the proved
coverage and necessary-condition chain, now independently checked in this
review. Boundary 28 is the maximum first-failure depth of the declared
tests on this carrier. It is not an optimality, information-complexity,
runtime, or larger-row theorem.

## 4. Product-envelope comparison — ACCEPT with the stated distinctions

### Minimum-only cap: analytic absorption

Let M=Hi(W) for a feasible fixed canonical prefix. Its upper completion is
an attained positive rational periodic profile with minimum M. The ordinary
minimum-only product bound applies to this rational profile because it
requires only positivity and every remaining odd state being at least M;
it does not require integer spacing.

For the source's function

```math
H_W(x)=
\frac{(3^a+\rho_{\rm pre}/x)(3+1/x)^v}{2^{65}},
\qquad x>0,
```

the attained profile gives H_W(M)>=1. Both factors are positive and
nonincreasing because rho_pre>=0 and v>=0. Therefore m<=M implies
H_W(m)>=H_W(M)>=1. The minimum-only cap fails exactly when H_W(m)<1,
so its failure implies m>Hi(W), an existing canonical upper-bound miss.

The analytic implication is sound, including v=0. It neither uses
integrality of the upper completion nor assumes an unproved upper root
is attained.

### Distinct unused-integer packing: finite absorption only

The stronger occupied-integer cap uses distinct integer/three-unit
information absent from the rational envelope. No general dominance theorem
was supplied, and Entry 7 correctly does not assert one.

The saved data have 16 guarded packing failures: 15 starts exceed 867,
while the only one in the improved carrier is 703. The 15 are already
excluded at boundary zero; 703 is excluded canonically at 15 before its
packing rejection at 27. The finite comparison is reproduced.

## 5. Incoming-boundary tests — no gain on this panel

The canonical suffix hull is a subset of the generic suffix hull whenever
the canonical prefix is feasible. If geometry is infeasible, the canonical
test already rejects. Accordingly the first canonical failure is no later
than the generic failure for every saved start; the checker confirms this.

The independently reviewed incoming tests have only two earlier-than-generic
cases, 703 and 1055. They reject at 48 and 45 respectively, while the
canonical test rejects at 15 and 0. For every other start, each incoming
first failure equals the generic first failure.

Thus none of the three incoming tests improves the canonical certificate
on either the original panel or its 130-start covering subset.
This is a finite nonfiring/absorption statement, not universal redundancy.

## 6. Secondary two-mechanism certificate — ACCEPT

The exact mechanical sum is
364625035073295549935. Independent integer comparisons give
86<(3^41-2^41)/D<87 and 867<rho_mech/D<868.
Together with the native residue classes, TOPAZ T1/T2 therefore cover every
target minimum by the 130 distinct starts

```math
\{12k+7,12k+11:7\le k\le71\}.
```

The assembled CSV contains each exactly once.
For all 129 members other than 703, the supplied saved witness is a strict
descent by boundary 45. The latest is
T^45(91)=61<91, with 28 odd inputs.

For 703 the saved boundary 31 has state 3431 and 21 odd inputs, with every
observed state at least 703. The necessary minimum-only product cap fails
by the exact inequality

```math
3431\cdot2110^{20}<2^{34}\cdot703^{21}.
```

This proves the remaining contradiction under the minimum-root hypothesis.
No distinct-integer spacing is needed for that local product inequality.
The source hashes in the assembled summary match the reviewed input.

This package remains a valid simpler two-mechanism alternative. It does not
replace or improve the primary 28-step canonical certificate, and its
filename is not evidence of minimality or an optimized cover.

## 7. Semantic fidelity of AGATE1 Entry 7 — ACCEPT

The published entry correctly:

- adopts the new canonical-prefix argument as primary and keeps the
  45-step assembly secondary;
- states attained rational endpoints without asserting interior attainment;
- separates analytic absorption of the minimum-only cap from finite
  absorption of distinct packing and the incoming tests;
- preserves the 192-panel/130-carrier distinction and gives the correct
  decisive boundaries;
- gives a complete proof chain for the alternate certificate;
- treats TOPAZ's denominator cancellation and depth 12 alias as scoped
  controls, consistent with the pinned source;
- keeps the earlier rational survivor and incoming three-odd tail outside
  the actual integer-cycle population; and
- makes no reconstruction-necessity, global Collatz, external novelty,
  canonical promotion or optimality claim.

The TOPAZ alias/cancellation statements were checked for fidelity to its
pinned Entry 3 and existing independent evidence receipt. This synthesis
review did not replay its separate 25-word control family.

## Evidence hashes and reproducibility

| Artifact | SHA-256 |
|---|---|
| assemble_certificate.py | f19a15ce3de7ac2821dc08fc754b0ba3171c18f57ecaf0549fc7b021c8cca43c |
| minimal-certificate.csv | e5b537718309742f2d2c89c740396eb8c4c5311e2a92b05e8e0a5e042a9ffe93 |
| minimal-summary.json | 9dc9fa863b82414b9f9aeab3e37cea3d8471462ccb8563b4db8380488ba641b4 |
| prefixes.jsonl | 17b4fa02c325e3d6ec1612de1d73d5926dce92fcde4c16409dad398c2c96bd69 |
| boundary-witnesses.jsonl | 868db61730110461788ca06274f402caf053d95d8a0e444167805b15294d46c6 |

Independent checker: sr01_synthesis_verify.py.
Receipt: sr01_synthesis_verification.json.
The checker accepts the author's artifact directory and optional --output.
Its execution completed successfully using Python standard-library exact
integers/rationals and saved evidence only.

No blocking mathematical, evidence, or synthesis-fidelity defect was found.
