# Independent anchored-repair review — JASPER2/01 §8

Date: **2026-10-30**, America/Los_Angeles.
Reviewer: independent noncoauthor internal helper `/root/control_review`; no separate SR02 identity claimed.
Reviewed object: [JASPER2/01 §8](../2026-10-30-sr02-JASPER2-01-work.md#8-anchored-uptake--common-integer-ends-and-a-complete-single-exchange-exclusion), including §8.1's exact anchored reduction, §8.2's T3 theorem, and §8.3's comparisons and limitations.
Reviewed whole-file SHA-256: `ae976e67d233d4e89aff5ae0d89f917ec8835b0c75874f20fb4f677d058f4662`.
Reviewed §8 bytes, from its heading through the then-current end of file: **9209 bytes**, SHA-256 `7a64d9992522b4d3fd4f4f15e74e599973e0e13a983244f675f8bf9f81ac8950`.
Disposition: **ACCEPT A1.1–A1.4, T3.1–T3.5, the bounded-root corollary, and the stated domain restrictions. No mathematical correction remains.**

This is an independent analytic and semantic review of the exact candidate draft. The reviewer did not coauthor §8.1's reduction or discover T3. An earlier adversarial review supplied an expository clarification of interval assignment; the exact draft incorporates it. Prior sections are not re-reviewed or newly certified here. No research computation, trajectory or word census, remote write, formal check, or canonical adoption was performed. File hashing identifies the reviewed text only.

## 1. Retained witnesses and source scope

The reviewed source construction is ONYX2/01 Entry 6, blob `f66cf778297453944ee86d71e116394d112c80f3`. Its head and selected tail meet at the SAME ordinary integer `m`; its full completed word has a different rational fixed root. The comparison source is AGATE2/01 Entries 2–3, blob `b1e6b08f2bdb992e8af2f8cb3d7cf3ad83f7b2b9`.

The source definitions and facts used here are:

- `m` belongs to E64 and is positive with `m<=68052`; `U` is its actual native 64-bit head, with weight `41<=a<=64`.
- `J` is a chosen genuine native tail ending at that same `m`, of length `5k` and weight `k`, for even `2<=k<=258`.
- `K=1401-a+3k/2`, `L=2394+2a-11k/2`, and `M=A^K B^L`, with `A=1110`, `B=10`; in particular `K>=1337` and `L>=1057`.
- The unmodified rational fixed root has reduced denominator `q>3^261`, prime to six, and satisfies the simultaneous head/tail localization congruences with `m`.
- At the actual tail entrance `y=T_J^{-1}(m)`, the first nonintegral backward B-block occurs at `r0=nu_3(y-1)+1<=4k+11<L`.

The source does not claim that its selected `J` represents every target tail, and §8 does not convert it into such coverage. T3 rejects closure at the chosen `m` without assuming that `m` is a minimum of the completed word.

## 2. Exact anchored middle target — ACCEPT

With `x=T_U(m)` and `y=T_J^{-1}(m)`, both endpoint states are ordinary positive integers on the retained finite history. For a replacement middle of the same length `N` and weight `V`, the affine formula gives exactly

```math
T_{UM'J}(m)=m
\iff T_{M'}(x)=y
\iff \rho(M')=2^Ny-3^Vx.
```

This is an equality of integers for an actual middle word, not independent endpoint optimization or an ambient residue-existence claim. If an actual binary word reaches this integer endpoint from the integer start, its branches are native: after the first wrong branch an uncancellable power-of-two denominator persists. This establishes native execution of the middle but does not by itself establish minimum alignment, avoidance, distinct states, or target coverage.

Write the original root in lowest terms as `X=P/q`, with `g0=D/q=gcd(D,rho(W))`, and let `mu=2^64*3^k`. The source congruences give

```math
P-qm=\mu t,
\qquad t\in\mathbb Z\setminus\{0\}.
```

Nonzero follows because `q>1`, so the reduced root cannot be the integer `m`. Since `gcd(P-qm,q)=gcd(P,q)=1` and `mu` is prime to `q`, division by `mu` gives `gcd(t,q)=1`.

Concatenation of fixed head and tail gives the exact integer difference

```math
\rho(UM'J)-\rho(UMJ)
=\mu\bigl(\rho(M')-\rho(M)\bigr).
```

Closure at `m` requires the left complete numerator to be `Dm`, while the original numerator is `g0P` and `D=g0q`. Therefore

```math
\mu\bigl(\rho(M')-\rho(M)\bigr)
=g_0(qm-P)=-g_0\mu t,
```

which proves `delta rho(M)=-g0*t`. Its exact determinant gcd is

```math
\gcd(D,\delta\rho(M))
=\gcd(g_0q,g_0t)
=g_0.
```

This does not require `g0` and `q` to be coprime. For a single separated exchange, the T2 difference formula contains its segment determinant as an integer factor. Hence `gcd(D,Fseg)` divides both `D` and the required correction and must divide `g0`. This condition is necessary only; the draft correctly does not claim it attains the exact target.

The baseline denominator bound does not automatically persist after repair, and its mixed-address cost is not an independent charge in addition to this same discrepancy. These qualifications are correct and material.

## 3. T3: two native gates force actual changes — ACCEPT

Suppose the exchanged word returns to the ordinary integer `m`. Its entire profile must then be native. Each native step on a positive integer is at most twice its input. At the fixed head endpoint,

```math
x\le2^{64}m<2^{81},
\qquad 0<11x+19<2^{85}.
```

The repeated-A identity is correct. Integrality after 22 unchanged A-blocks would force `2^88` to divide `11x+19`, impossible at the displayed size. Some source bit therefore changes in middle positions 0 through 87.

At the terminal end, retaining `J` and the return value `m` retains its unique integer entrance `y`. If the last `r0` B-blocks were unchanged, inverse execution would produce a noninteger entrance. Some changed bit must therefore lie in that terminal B-region. This does not assert that every block in the region changes.

The separation bound follows directly from the parameter range:

```math
L-r_0\ge2383+2a-\frac{19}{2}k\ge14.
```

Both edit requirements concern the actual changed bits, not arbitrary declared window locations.

## 4. T3: all interval placements are covered — ACCEPT

For disjoint exchanged intervals `[p,p+h)` and `[s,s+h)` with `p+h<=s`, some changed bit before position 88 implies `p<88`, even before deciding which interval contains that bit. Disjointness gives `h<=N/2`, and

```math
4K-N/2=2K-L=408-4a+17k/2\ge169.
```

Thus the earlier interval ends before `4K` and lies wholly in the A-region. The forced terminal changed bit lies in the later interval. This handles a proposed long interval spanning both gates and a proposed placement of both intervals near the first gate.

A length-h A-substring has at most `h/4+3/4` zeros. If the later interval straddles the A/B boundary with `b` B-bits, its A part has at least `(h-b)/4-3/4` zeros and its B part at least `b/2-1/2`. Equality of zero counts therefore forces `b<=8`. Reaching the terminal changed-bit region instead requires `b>2(L-r0)>=28`, a contradiction.

The later interval is consequently wholly in B, with at least `h/2-1/2` zeros. Equal zero counts force `h<=5`. Exact boundary cases are covered: an interval starting at the A/B boundary is wholly in B, and one ending there cannot meet the terminal changed-bit requirement. No alignment of either exchange window with the original blocks is assumed.

## 5. T3: the remaining unchanged run contradicts closure — ACCEPT

The earlier start is at most 87 and its length at most 5, so all its changed positions precede boundary 92. The later interval is entirely in B. Therefore all A-blocks from aligned boundary `92=23*4` onward are unchanged.

At that boundary, the hypothetical native state `z` occurs 156 steps from `m` and satisfies

```math
0<z\le2^{156}m<2^{173},
\qquad 0<11z+19<2^{177}.
```

At least the next 45 A-blocks are present and unchanged, since `K>=1337`. Integrality at their endpoint requires `2^180` to divide `11z+19`, contradicting its strict positive upper bound. This proves T3.1 for the entire declared exchange class, including phase-changing exchanges.

## 6. Bounded-root corollary and comparison — ACCEPT

The exchanged word retains the target counts and positive determinant. If its fixed root `X'` is an integer, the full word is native. The unchanged initial 64 bits then place `X'` and `m` in the same residue class modulo `2^64`. If `0<X'<68052`, the two positive integers differ by less than `2^64`, hence are equal. T3 excludes that equality.

The bounded-root corollary requires the stated upper bound on the displayed root, but no additional true-minimum premise. The theorem itself rejects closure at `m` even if the repaired word fails the original minimum alignment or determinant ceiling.

The comparison distinguishes the results correctly. T2 is a full-row nonneutrality theorem; it cannot prohibit a phase-changing repair from reaching zero. T3 is a narrower anchored exclusion based on native gates and regional zero densities, and does not use T2 as an extra arithmetic charge. AGATE2's aligned distributed-repair law has different baseline and minimum-rooted quantifiers. The draft does not substitute one domain for another or claim external novelty.

Multiple exchanges, arbitrary middle replacements, other middle arrangements, changes to the retained head or tail, and full-row coverage remain outside T3. A replacement is not required to retain the baseline's large denominator. The exact anchored attainment question outside the excluded class remains unresolved.

**Final verdict: ACCEPT the SHA-256-pinned §8 at its stated domains. No mathematical or scope correction is required.**
