# CTF Closure Round — Theory Review

Date: 2026-07-30

Status: prepared for direct GPT Pro submission; not submitted

## Prior context and requested review

Use the **CTF Post-Pilot Computation Review** dated 2026-07-29, already
supplied in this theory thread, as the prior state. The material below
gives the new proved interfaces needed for the next theoretical push. All notation needed to read this round is restated.

Please assess what conceptual understanding these findings provide about the
integer obstruction mechanics and what theoretical openings, if any, they
create. Seek an organizing principle or characterization. You may strengthen, combine, redirect, or reject the current routes, and you are welcome to propose a different architecture if the evidence suggests one.

What, if anything, do these exact findings change about the obstruction
mechanics and the prospects for closure? Develop the strongest proof opening
you find warranted, or explain why no such opening follows. In particular,
consider whether the full-zero/cap-primitive hypotheses could introduce
structure absent from this generic finite population, and whether any
resulting idea actually reaches CTF-C1, CTF-C2, or only an intermediate
interface. You need not organize the answer around fibers, seams, response
order, cap recurrence, quotient lifting, or any other framing suggested by
the computation.

Do not run a large search. Small local calculations are welcome. Recommend new
tractable computations can be proposed.

## Exact setting for the new round

Fix a coprime positive-$D$ row

```math
D=2^n-3^u>0,
\qquad
z=n-u,
\qquad
a_t
=
\left\lfloor\frac{(t+1)z}{u}\right\rfloor
-
\left\lfloor\frac{tz}{u}\right\rfloor.
```

With cyclic temporal indices, put

```math
A=\mathsf A_a^{\mathrm{br}},
\qquad
(Ax)_t=2^{a_t+1}x_{t+1}-3x_t.
```

Write $\operatorname{cl}_A(q)$ for the class of $q\in\mathbb Z^u$ in
$\operatorname{coker}(A)$.

An endpoint-displayed legal profile is

```math
L=(L_0,\ldots,L_u),
\qquad
L_0=L_u=0,
\qquad
L_t\ge0,
\qquad
L_{t+1}\le L_t+a_t.
```

Write $H=\max_tL_t$. Its native and common-height sources are

```math
v_t^{\mathrm{temp}}(L)=2^{H-L_t},
\qquad
v_t^{\mathrm{temp},[z]}(L)=2^{z-L_t},
```

and the common-height obstruction used in this round is

```math
\operatorname{Obs}_z(L)
=
\operatorname{cl}_A
\left(
v^{\mathrm{temp},[z]}(L)
\right).
```

Native-height and common-height equality are different relations.

For $0\le k\le H$, let

```math
e_t^{[k]}=\mathbf 1_{\{H-L_t=k\}},
\qquad
\operatorname{Cap}_k(L)=\sum_{r=0}^k2^re^{[r]},
\qquad
\operatorname{NCap}_k(L)
=
2^{-k}\operatorname{cl}_A(\operatorname{Cap}_k(L)).
```

Set $\operatorname{NCap}_{-1}=0$. Depths $k<H$ are proper. A profile is
**full zero** when
$\operatorname{cl}_A(v^{\mathrm{temp}}(L))=0$ and **cap-primitive** when
every proper raw cap class is nonzero. Positive integral dense repayment
means

```math
A\eta=v^{\mathrm{temp}}(L),
\qquad
\eta\in\mathbb Z_{>0}^u.
```

For a common-height-neutral pair $L,M$, define

```math
d_1(L,M)=\sum_{t=0}^{u-1}|L_t-M_t|,
\qquad
\Delta y
=
A^{-1}
\left(
v^{\mathrm{temp},[z]}(M)-v^{\mathrm{temp},[z]}(L)
\right)
\in\mathbb Z^u.
```

An **interval atom** has no third member of its complete fiber
coordinatewise between its endpoints. A **strict-rank atom** has no third
member $K$ with

```math
\max\{d_1(L,K),d_1(K,M)\}<d_1(L,M).
```

The standard-seam test uses the canonical root split of the lower-mechanical
word, forms the two symmetric endpoint mixes across its children, and asks
whether both mixes are distinct from both endpoints, legal, have the same
directly recomputed common-height class as the endpoints, and give two
strictly lower-rank child pairs.

## New proved interfaces

All four results below are proved on one fixed positive-$D$ binary clock.

- **CTF-R13a — cover charge.** Adding one eligible cell $(t,h)$ changes
  common-height obstruction by
  $-2^{z-h}\operatorname{cl}_A(e_t)$, a class of exact additive order $D$.
  When $D>1$ it is nonzero, so no legal cover is neutral and every inherited
  Hasse graph inside a full fiber is discrete.

- **CTF-R13b — cap ribbons and minimal zero.** Proper cap deletion changes
  common-height obstruction by the unit multiple
  $2^{z-H}\operatorname{cl}_A(\operatorname{Cap}_k(L))$. If a fixed-height
  zero fiber is nonempty and the empty ideal is nonzero, an
  inclusion-minimal nonzero zero ideal exists and is cap-primitive. This is
  inclusion minimality, not height minimality, uniqueness, or a generic
  rerooting theorem.

- **CTF-R14 — vertical cap calculus.**

  ```math
  \operatorname{NCap}_k
  =
  \frac12\operatorname{NCap}_{k-1}
  +
  \operatorname{cl}_A(e^{[k]}).
  ```

  The result also gives the exact bounded-representative recurrence,
  nonnegative integral transfer flow, bounded positive ceiling debt, and
  source-free interval identities. Under full zero and cap-primitivity the
  cap path is zero-to-zero with every proper state nonzero. The terminal
  flow-sum conclusion additionally requires positive integral dense
  repayment. No existing clause rules out an injective such path.

- **CTF-R14a — raw collision exchange.** If

  ```math
  0\le i<j<H,
  \qquad
  \operatorname{cl}_A(\operatorname{Cap}_i(L))
  =
  \operatorname{cl}_A(\operatorname{Cap}_j(L)),
  ```

  then the two proper deletion children are legal, have height $H-1$, and
  have the same obstruction class, while

  ```math
  A^{-1}
  \left(
  \operatorname{Cap}_j(L)-\operatorname{Cap}_i(L)
  \right)
  \in2\mathbb Z_{>0}^u.
  ```

  A normalized-state collision, a proper-primary collision, or a neutral
  source-to-child edge does not meet this hypothesis. R14a alone supplies no
  legal decomposition.

The inherited positive first-return interface remains relevant. For the $m$
cyclic top-to-top intervals $I_i$, positive entrance states $x_i$, and
interval multipliers $A_i=\prod_{t\in I_i}2^{a_t+1}$ and
$B_i=3^{|I_i|}$, CTF-R3 gives

```math
A_ix_{i+1}-B_ix_i=q_i^{\mathrm{FR}}>0,
\qquad
\prod_i
\left(
1+\frac{q_i^{\mathrm{FR}}}{B_ix_i}
\right)
=
\frac{2^n}{3^u},
```

```math
\frac{q_i^{\mathrm{FR}}}{B_i}\ge\frac19,
\qquad
B_ix_i\equiv-q_i^{\mathrm{FR}}\pmod{A_i},
\qquad
A_ix_{i+1}\equiv q_i^{\mathrm{FR}}\pmod{B_i},
\qquad
m+H\le z+1.
```

## Computation snapshot

### Preflight — initial CS-1 and CS-2 calibration

**Computed.** The first frozen schema joined the 13
row-minimum-cardinality M3 exchanges to their authoritative profile pairs,
reconstructed their native and common-height classes, and independently
reconstructed the raw cap classes on all 80 M4b deletion edges. The latter
form 25 unordered same-source proper-depth pairs.

**Data stats.**

| quantity | count |
|---|---:|
| selected M3 representatives | 13 |
| authoritative joins and signed histories reconciled | 13 / 13 |
| pairs with native endpoint heights differing by one | 13 |
| pairs neutral after common-height reindexing | 0 |
| M4b deletion edges | 80 |
| stored M4b raw cap classes independently reconstructed | 80 / 80 |
| unordered same-source proper-depth pairs | 25 |
| full raw cap collisions | 0 |

**Specific cases.**

- Every selected M3 pair has nonzero native obstruction residue. Since its
  endpoint heights differ by one, common-height reindexing multiplies one
  endpoint class by $2$, so none remains neutral.
- The 25 cap-depth pairs have pairwise-distinct reconstructed raw cap
  residues within each source.
- Both proposed analyzers would therefore have stopped before their central
  predicates. No tool or result artifact was created for these vacuous
  inputs; the frozen schemas were retained and the accepted adaptive round
  below replaced the calibration set.

### CTF-E15 / Probe A — complete incidence and cap-collision census

**Computed.** The probe made two complete passes over every nonzero
endpoint-displayed legal profile on

```math
(n,u)\in
\{(5,3),(7,4),(8,5),(12,7),(13,8),
(18,11),(21,13),(23,14),(27,17),(29,18)\}.
```

There are 1,552,622 positive profiles. Because $z\le11$ and legality gives
$0\le L_t\le z$, these ten legal lattices are exhaustive. The probe added
one typed zero control per row, independently reconstructed every bridge,
height, source, character, cap sequence, and status flag with exact
integers, grouped the augmented population by $\operatorname{Obs}_z$, and
tested every unordered pair of proper cap depths. Only after the full counts
were stable did it project the fixed-height and cap classes to every proper
prime-power divisor of $D$. The schema is
`ctf-closure-adaptive-e1-v1`; the pinned profile input SHA-256 is
`0c81ce0232fc00e7cadd4cd1059f0a451602ded836f31727758ff3ebb7567621`.
The detached run completed in 238.598 seconds.

**Data stats — full incidence and raw caps.**

| row | positive profiles | full classes including control | repeated fibers | repeated members | neutral pairs | proper-depth pairs | raw collisions |
|---|---:|---:|---:|---:|---:|---:|---:|
| $(5,3)$ | 1 | 2 | 0 | 0 | 0 | 0 | 0 |
| $(7,4)$ | 4 | 5 | 0 | 0 | 0 | 1 | 0 |
| $(8,5)$ | 6 | 7 | 0 | 0 | 0 | 1 | 0 |
| $(12,7)$ | 65 | 66 | 0 | 0 | 0 | 63 | 0 |
| $(13,8)$ | 98 | 99 | 0 | 0 | 0 | 102 | 0 |
| $(18,11)$ | 1,767 | 1,768 | 0 | 0 | 0 | 3,990 | 0 |
| $(21,13)$ | 9,689 | 9,688 | 2 | 4 | 2 | 27,400 | 0 |
| $(23,14)$ | 35,529 | 35,530 | 0 | 0 | 0 | 130,495 | 0 |
| $(27,17)$ | 312,454 | 307,338 | 5,092 | 10,209 | 5,142 | 1,356,035 | 0 |
| $(29,18)$ | 1,193,009 | 1,192,893 | 117 | 234 | 117 | 5,965,656 | 0 |
| **total** | **1,552,622** | **1,547,396** | **5,211** | **10,447** | **5,261** | **7,483,743** | **0** |

The augmented fibers consist of 1,542,185 singletons, 5,186 doubletons,
and 25 tripletons; the maximum size is three. No repeated fiber contains a
zero control, and the common-height zero-class population is zero.

**Data stats — proper-primary projections.** Each projected neutral count
is partitioned into full lifts and quotient-only equalities. Every projected
raw collision is quotient-only; the full raw-collision count is zero
throughout.

| row | modulus | projected neutral | full lifts | quotient-only | projected-zero nonfull profiles | projected raw collisions |
|---|---:|---:|---:|---:|---:|---:|
| $(12,7)$ | 23 | 83 | 0 | 83 | 2 | 3 |
| $(12,7)$ | 83 | 16 | 0 | 16 | 0 | 2 |
| $(13,8)$ | 7 | 655 | 0 | 655 | 15 | 8 |
| $(13,8)$ | 233 | 13 | 0 | 13 | 0 | 1 |
| $(18,11)$ | 11 | 141,240 | 0 | 141,240 | 162 | 285 |
| $(18,11)$ | 7,727 | 96 | 0 | 96 | 0 | 0 |
| $(23,14)$ | 79 | 7,975,769 | 0 | 7,975,769 | 453 | 934 |
| $(23,14)$ | 45,641 | 11,752 | 0 | 11,752 | 2 | 10 |
| $(27,17)$ | 5 | 9,765,451,830 | 5,142 | 9,765,446,688 | 61,347 | 324,904 |
| $(27,17)$ | 71 | 687,528,126 | 5,142 | 687,522,984 | 4,260 | 17,131 |
| $(27,17)$ | 14,303 | 3,381,003 | 5,142 | 3,375,861 | 23 | 113 |
| $(29,18)$ | 137 | 5,194,356,934 | 117 | 5,194,356,817 | 8,676 | 38,677 |
| $(29,18)$ | 1,090,879 | 612,272 | 117 | 612,155 | 3 | 1 |

**Specific cases.**

- Repeated full fibers occur only on $(21,13)$, $(27,17)$, and $(29,18)$.
  The much larger $(23,14)$ language has none despite millions of projected
  equalities.
- The 13 projected raw-collision counts sum to 382,069, but none lifts.
  The same panels contain 74,943 projected-zero but nonfull profiles.
  Projected equality is therefore not a full-cokernel equality, a full-zero
  tower, or a CTF-R14a witness.
- No one of the 7,483,743 full proper-depth comparisons meets the
  raw-collision hypothesis of CTF-R14a.
- The SQLite database passes `PRAGMA quick_check`; the failure stream and
  full raw-collision record stream are empty. Seven focused incidence tests
  and independent row, witness, projection, and cross-artifact audits pass.

### CTF-E15 / Probe B — complete neutral-pair geometry

**Computed.** The authoritative hardened atom probe recovered all 10,447
members of the 5,211 repeated full fibers and enumerated all 5,261 unordered
pairs. For every pair it computed interval and strict-rank atomicity,
canonical recursive decompositions, meet/join behavior, the exact integral
response $\Delta y$, standard-word support and root-seam mixes, and every
applicable native-height M3 certificate. The frozen resource contract
required exactly 75 possible third-member splitter checks. The authoritative
schema is `ctf-closure-fixed-height-atoms-v1`; the repeated-member and M3
input SHA-256 values are
`b27d89fb44d9ef7d99a2151bd4707f243c4abbfd1657d7e7821768a8656ae067`
and
`f99057def75dcff443e8903dd7f6f3b016f1d03eb92df4c4291adb73d1fa2d8c`.
The detached run completed in 4.753 seconds.

**Data stats.**

| row | pairs | interval atoms | strict-rank atoms | strict decompositions | comparable | M3 matches | maximum rank |
|---|---:|---:|---:|---:|---:|---:|---:|
| $(21,13)$ | 2 | 2 | 2 | 0 | 0 | 0 | 24 |
| $(27,17)$ | 5,142 | 5,142 | 5,118 | 24 | 1,301 | 1,014 | 62 |
| $(29,18)$ | 117 | 117 | 117 | 0 | 0 | 5 | 43 |
| **total** | **5,261** | **5,261** | **5,237** | **24** | **1,301** | **1,019** | **62** |

There are 1,019 equal-native-height pairs and 4,242 cross-height pairs.
The probe scanned the 11,667-pair authoritative M3 table. All 1,019 required
matches were found and passed their endpoint, scaling, terminal, and
common-tail certificates. Pair ranks range from 9 to 62.

**Specific cases.**

- Every pair is an interval atom. In 24 of the 25 tripleton fibers, exactly
  one pair has a unique nongeodesic third member that lowers both child
  ranks. All 25 tripletons occur on $(27,17)$, and every recursive
  decomposition terminates after one step.
- Exactly 1,301 pairs are coordinatewise comparable; their meet and join
  are the endpoints and remain in the fiber. The other 3,960 are
  incomparable, and neither meet nor join returns to the fiber.
- Every response has full cyclic support and no zero coordinate. Under the
  frozen orientation, 871 responses are strictly positive and 4,390 are
  strictly negative; none has mixed signs.
- Every edit support meets both children of the root standard-word node.
  Both seam mixes lower rank; at least one is legal for every pair and both
  are legal for 2,003. No mix has the endpoint common-height class or
  belongs to the endpoint fiber, so no pair is standard-seam-splittable.
- The durable outputs contain 5,261 catalog, pair, atom, and decomposition
  records plus 5,211 fiber aggregates. Pair and atom tables are
  byte-identical because every pair is an interval atom.
- An initial detached atom pass completed in 4.372 seconds with no
  mathematical validation failure and the same core totals: 5,261 interval
  atoms, 5,237 strict-rank atoms, 24 decomposable pairs, zero standard-seam
  splits, 1,019 M3 certificates, maximum rank 62, and maximum decomposition
  depth one. It was superseded after an independent recording-contract audit
  found missing exact-cardinality gates, durable catalog state, complete
  atom rows, and fiber aggregates. The hardened pass repaired those issues
  and is the sole authoritative source. Its failure stream is empty; eight
  focused tests and independent identifier, decomposition, response, M3,
  and aggregate audits pass.

## Evidence boundary

This round proves no universal atomicity or raw-cap injectivity theorem. It
contains no nonzero full-zero profile and therefore does not exercise the
antecedent of CTF-C1 or the minimal-zero branch of CTF-R13b. It does not
instantiate CTF-R14a, provide a seam-composition theorem, or establish any
implication from proper-primary equality to full equality.

Interpretations must also keep separate:

- native-height and common-height neutrality;
- normalized, projected, and genuine raw cap collisions;
- inclusion minimality and height minimality;
- ambient vector decomposition and legal profile decomposition; and
- a legal path that leaves a fiber and connectivity within that fiber.

The preregistered finite branches are complete. This does not prohibit a
new computation, but further unconditioned row expansion, genealogy, or
vertical-gap enumeration has no identified discriminator in the present
evidence.
