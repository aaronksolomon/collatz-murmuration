# Independent review — two-sided native chronology

Date: 2026-11-14 UTC.
Reviewer: `/root/certificate_review`, scoped independent noncoauthor helper
under JASPER3; no separate SR03 identity.

**Mathematical verdict: ACCEPT (CH.1)–(CH.6), their stated boundary
application, and the mathematical assembly in JASPER3/03 §§1–3 at the
revisions pinned below. Scientific verdict: RETAIN the two-sided native
capacity and exact selected-predecessor defect; RESTRICT the boundary
rejection to a calibration and a separation from the explicitly stated /02
profile projection.** No proof of full-row exclusion, new correction
resource, native realization, external priority, or universal recovery law
is established by this receipt.

The inherited interval estimates give a **strict** error bound. The source's
phrase “at most” before its strict final conclusion is an imprecise summary
of that inherited estimate, not a mathematical failure; §4 below supplies
the strict chain explicitly.

## 1. Actual objects, dependencies, and method

I read the actual [chronology_analysis.md](chronology_analysis.md), including
the complete derivation and its scope statements, at SHA-256
`eb5d17fdce76b57ec06304edc538a44e10f5eaef08888c51febccd23e033968f`.
I also read the initial opening and §§1–3 of
[JASPER3/03](../2026-11-13-sr03-JASPER3-03-work.md) at SHA-256
`e1c468b7ab30ccc8bd6cfe2c4123ea8f718204b2972b5d37403b27c7949bd340`.
These hashes were computed from the actual local bytes. Later appended
status, publication metadata, and any later mathematical sections are not
implicitly covered by this receipt.

The frozen /02 work has SHA-256
`4f646d157879f781938ed40e0b3ec8b4bd4812fdc6b21560677444d1d63920bc`.
For this review I refreshed its singleton-high connector in §6, its strongest
boundary conditions in §9, the terminal contribution, and the all-length
definition of $K_p$. The material dependencies are:

| Object | Exact SHA-256 or adopted source pin | Use |
|---|---|---|
| [Terminal contribution](../2026-11-13-sr03-JASPER3-02-files/terminal_capacity_contribution.md) | `4321df52d981bb2adfadaf6d03f920ddaf932af02c7f7804a52633c9b0321b78` | One native progression, CRT alignment, strict interval errors and the common-phase crossing estimate. |
| [Terminal review](../2026-11-13-sr03-JASPER3-02-files/terminal_capacity_review.md) | `41b0d3ab8363fb0b8e68663e2c409264c58fc1c2ce0b8537df806fb66a17ba4c` | Prior independent acceptance of that counting lemma. |
| [Joint-capacity review](../2026-11-13-sr03-JASPER3-02-files/joint_capacity_review.md) | `63ad311a336dbac61ab1af8e29f1f0445e017f714f3d53387704778ac43f9122` | Prior independent acceptance of the actual singleton connector and transfer of the terminal lemma. |
| [Profile certificate](../2026-11-13-sr03-JASPER3-02-files/profile_capacity_certificate.md), §2 | `001a04414c5de49768cdca8ad769847741c325f24835bc7970d5a73bdecf9d60` | Exact all-length $K_p$ and its nonnegative decomposition. |
| [Shared-image contribution](../2026-11-13-sr03-JASPER3-02-files/shared_image_challenge.md) | `bb344eaecf130e97cc6cf80e740caea644e2f894a67a2caa2a62e3ec7fe7b806` | Frozen stronger /02 capacity and boundary calibration. |
| [Calibration receipt](../2026-11-13-sr03-JASPER3-02-files/shared_image_calibration_review.md) | `31718cc3b7cbeec2711db54131acdf8641714a5ee1a2aacc14bdc45d494fd9ac` | Separately accepted $h\ge1313$, $m\le891503$, and the $h=1313$ equalities. |
| Adopted SRBC common context/R1–R3 | Git blob `9c3d650e8454f42145fe9bde22e4ec238c443243` | Actual least cycle, distinct three-unit states, low-band injectivity/word cells, and the adopted context behind /02. |

The SRBC source was directly inspected in the preceding independent reviews;
this continuation uses that same pinned dependency. The geometric lemma is
checked here independently of the /01 finite catalogue and of any optimizer.
The numerical boundary consequence remains conditional on the reviewed /02
imports; this receipt does not turn coordination candidates into canonical
adoption.

Method: source reads, independent algebra, and hand exact arithmetic. No
research program, solver, population search, native census, trajectory
extension, or new experiment was executed. Hashing identifies source bytes
only. I did not coauthor the candidate, edit its source or parent work, or
make a remote write.

## 2. One cyclic selection and its actual path

**ACCEPT the selection and indexing.** The outgoing flag $s_i$ selects the
high block between low episodes $i$ and $i+1$. Thus

```math
J_{p,r}=\sum_i(1-s_i)
\mathbf1_{\{\ell_i\ge p\}}\mathbf1_{\{\ell_{i+1}\ge r\}}
```

is an ordered-neighbor count. In particular $J_{1,r}=E_r$ by a cyclic
index shift, since every low episode has positive length. No individual
outgoing flag is incorrectly replaced by an incoming flag.

The chosen source is the first of the last $p$ low states in episode $i$.
There are $p-1$ low transitions, two transitions across the actual singleton
high, and $r-1$ low transitions afterward. The total is exactly $p+r$.
Different qualifying junctions have sources in different low episodes, so
their source states are distinct on the least cycle. They cannot be counted
as several copies of one native integer start.

The explicit guard $p+r<u$ is retained. The $J_{j,r}$ terms subsequently
used in (CH.5)–(CH.6) satisfy it as well because $2\le j\le p$. The
episode context includes the stated nonempty intervening high blocks; no
claim about an all-low cyclic decomposition is needed.

## 3. Cells, boundaries, and image disjointness

**ACCEPT $C\le p+r$.** Start with the at most $p$ ordinary half-open word
cells for $F_m^{p-1}$. On each cell the prefix is affine with positive
derivative and has an interval image. Intersecting that image with the
connector domain $[a,2m)$, where $a=(4m-1)/3$, only trims or discards it.
It cannot create two components.

The surviving prefix images are disjoint because the prefix is injective.
Consequently the connector cut $d=(16m-5)/9$ lies in the interior of at
most one such image interval, and adds at most one cell. The connector's
two image intervals are

```math
\left[\frac{6m+1}{4},2m\right),\qquad
\left[m,\frac{18m+5}{16}\right).
```

Their separating gap is $(6m-1)/16>0$ for $m>1$. Thus the connector
remains injective across both branches. Each of the at most $r-1$ suffix
cuts can likewise have at most one preimage under the preceding injective
composition. This proves

```math
C\le p+1+(r-1)=p+r.
```

All resulting final images are half-open, pairwise disjoint intervals in
$[m,2m)$. Endpoint cuts do not add an extra piece. The cases $p=1$ or
$r=1$ are included. For $p=1$ the count is exactly the inherited
$r+1$-cell upper bound for $E_r$.

This is a single injective composition. It does not make the invalid
one-copy union inference for two overlapping /02 image families, and needs
no multiplicity correction from that different construction.

## 4. Native phase, source condition, and strict finite remainder

**ACCEPT the transferred native bound.** A complete $b=p+r$ transition
word with exponent sum $A$ has the full native source class modulo
$2^{A+1}$, including terminal oddness. Its terminal progression has step
$Q=2\cdot3^b$. The connector exponents do not change this step: it depends
on the number of odd transitions, not on their exponent sum.

The original selected source is a three-unit, so exactly one index class
modulo three is forbidden. The last low state has its own actual successor
at least $m$. On the same progression, the inherited CRT normalization
therefore yields the lower pattern
$\{1,5,7,11\}\pmod{12}$ and upper pattern
$\{1,2,5,7,10,11\}\pmod{12}$. Their densities are respectively $1/3$
below $a$ and $1/2$ at or above $a$. The normalization is common to both
regions; their phases have not been optimized separately.

The accepted half-open interval errors are strictly below $4/3$, $2$,
and $7/3$ for a lower, upper, and crossing cell respectively. Disjoint final
images allow at most one crossing cell. If a crossing occurs, the total
error is strictly below $2(C-1)+7/3=2C+1/3$; otherwise it is strictly
below $2C$. An empty cell family is trivial. This supplies the strictness
used for integer rounding in (CH.4), despite the source's weaker wording
“at most” in its preceding sentence.

Bounding the occupied lower and upper image lengths by the whole two
regions gives exactly

```math
\frac{1}{2\cdot3^b}
\left(\frac{m-1}{9}+\frac{2m+1}{6}\right)
=\frac{8m+1}{36\cdot3^b}.
```

Together these facts prove the stated strict bound, with every filter
applied to the same actual start and its forced full path. Consequently
$U_b=\lceil(8m+1)/(36\cdot3^b)+2b+1/3\rceil-1$ is the correct integer
upper bound, including an integral right-hand side.

No canonical ranks, fixed moderate row, mechanical-language height guard,
or /01 episode cap enter this capacity argument. The theorem as written is
a count on one actual cycle; its geometric counting mechanism uses the
specified path and source/terminal predicates. This receipt does not add
an unstated broader path-class theorem.

## 5. Exact selected-predecessor deficit

**ACCEPT (CH.5)–(CH.6).** For every positive integer $\ell$,

```math
(p-\ell)_+=\sum_{j=2}^{p}\mathbf1_{\{\ell<j\}}.
```

Multiplying by the selected singleton-high/following-length indicator and
summing gives exactly

```math
D_{p,r}=(p-1)E_r-\sum_{j=2}^{p}J_{j,r}.
```

The selection factor is zero or one. Thus $D_{p,r}$ is at most the first
nonnegative sum in the inherited $K_p$, and hence at most $K_p$ itself.
Replacing each $J_{j,r}$ by its upper bound has the asserted inequality
direction. The unweighted difference $E_r-J_{p,r}$ also has precisely the
claimed interpretation.

This locates a selected part of an existing defect. It does not create a
second correction budget or license adding the same canonical charge twice.

## 6. Exact numerical consequence and assembly

**ACCEPT the two exact substitutions.** At $M=891503$ one has
$8M+1=7132025$. The relevant rational upper bounds are

| Quantity | Exact strict upper bound | Integer upper bound |
|---|---:|---:|
| $J_{3,4}$ | $8260517/78732=104+72389/78732$ | 104 |
| $J_{2,4}$ | $7455701/26244=284+2405/26244$ | 284 |

Both fractional remainders lie strictly between zero and one. At $h=1313$,
the accepted /02 conditions give $K_3=0$, $E_4=825$, and $m\le M$.
The first sum in $K_3$ forces every low length to be at least three.
Therefore $J_{3,4}=825$, contradicting its upper bound 104.

This excludes the entire $h=1313$ stratum under those imports, not only
the displayed /02 profile. Combining it with /02's lower bound gives the
unoptimized consequence $h\ge1314$ already stated in the parent assembly.
It does not exclude the full moderate row.

The more explicit deficit statements also check:

```math
825-284=541,\qquad 825-104=721,\qquad
2\cdot825-284-104=1262.
```

Thus the selected predecessor counts and the bound $K_3\ge1262$ are
correct if $E_4=825$ at this cap. The first two populations are nested;
the weighted identity, rather than their being disjoint populations,
justifies the sum of deficits.

The parent opening and §§2–3 accurately distinguish this contradiction,
the retained general relation, the unoptimized numerical consequence,
and the unresolved full-row problem. The future double-high discussion is
a research question, not an accepted extension of singleton injectivity.

## 7. Scientific consequence and review boundary

Relative to the explicit /02 selected profile projection, this is a strict
information gain: its attaining $h=1313$ profile satisfies those selected
old rows but violates the newly retained necessary native adjacency
condition. The reusable content is the two-sided capacity and the exact
short-predecessor defect. The old native progression, three-unit filter,
terminal gate, discrepancy estimates, and singleton connector remain
credited inputs; $p=1$ is exactly the old $E_r$ bound.

The parent now identifies external 112/v1 as a stronger-prior comparison:
its different finite chronological canonical-start charge is reported to
reject the same boundary when combined with /02 saturation. I have not
independently read or certified that external paper or its translation in
this scoped review. That comparison is not a premise of the native proof,
and the owner's/prior auditor's separate receipt must support any detailed
claim about it. This review therefore accepts no assertion that the
boundary was previously undecidable after all applicable priors, or that
this is the first chronological rejection.

**Final disposition:** ACCEPT the inspected mathematical claims and their
conditional assembly; RETAIN the ordered-neighbor native interface;
RESTRICT the scientific boundary claim as above. No new research execution
or mathematical extension is supplied. Frozen /01 and /02, the parent work,
and the authored contribution are unchanged by this reviewer.
