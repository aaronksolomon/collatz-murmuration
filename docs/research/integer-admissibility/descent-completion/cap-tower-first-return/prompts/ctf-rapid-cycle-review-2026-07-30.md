# CTF Rapid Cycle — Theory Review

Date: 2026-07-30

## Exact setting

Fix integers $u,z\ge1$ with $z\le u$, put $n=u+z$, assume
$\gcd(u,z)=1$, and take

```math
D=2^n-3^u>0,
\qquad
a_t
=
\left\lfloor\frac{(t+1)z}{u}\right\rfloor
-
\left\lfloor\frac{tz}{u}\right\rfloor.
```

With cyclic temporal indices, set

```math
A:=\mathsf A_a^{\mathrm{br}},
\qquad
(Ax)_t=2^{a_t+1}x_{t+1}-3x_t.
```

Write $\operatorname{cl}_A(q)$ for the class of $q\in\mathbb Z^u$ in
$\operatorname{coker}(A)$. The canonical integral character

```math
\operatorname{Char}_a:\mathbb Z^u\longrightarrow\mathbb Z
```

satisfies

```math
\operatorname{Char}_a(Ax)=Dx_0,
\qquad
\operatorname{cl}_A(q)=0
\iff
D\mid\operatorname{Char}_a(q).
```

Reduction of $\operatorname{Char}_a(q)$ modulo $D$ identifies the cokernel
class with a scalar residue.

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

Write $\operatorname{Legal}(a)$ for the resulting finite lattice and
$H=\max_tL_t$. Since $H\le z$, every profile has the common-height source

```math
v_t^{\mathrm{temp}}(L)=2^{H-L_t},
\qquad
v_t^{\mathrm{temp},[z]}(L)=2^{z-L_t},
\qquad
\operatorname{Obs}_z(L)
=
\operatorname{cl}_A
\left(v^{\mathrm{temp},[z]}(L)\right).
```

A nonzero profile is **full zero** when

```math
\operatorname{cl}_A
\left(v^{\mathrm{temp}}(L)\right)=0.
```

Because the common-height source is a dyadic unit multiple of the native
source, this is equivalent to $\operatorname{Obs}_z(L)=0$. A full-zero
profile is **cap-primitive** when no proper cap character is divisible by
$D$. The inherited CTF-C1 descent asks whether a nontrivial full-zero
profile must have a proper cap whose character is divisible by $D$; the
ultimate closure target is to exclude a nontrivial full-zero candidate.

For $0\le k\le H$, put

```math
e_t^{[k]}=\mathbf1_{\{H-L_t=k\}},
\qquad
\operatorname{Cap}_k(L)=\sum_{r=0}^k2^re^{[r]},
\qquad
\operatorname{CapChar}_k(L)
=
\operatorname{Char}_a\!\left(\operatorname{Cap}_k(L)\right).
```

Depths $k<H$ are proper. For a divisor $q\mid D$, a profile is
**projected zero modulo $q$** when
$\operatorname{Char}_a(v^{\mathrm{temp},[z]}(L))\equiv0\pmod q$. The
projected descent predicate tested below is

```math
\exists\,k<H:
\operatorname{CapChar}_k(L)\equiv0\pmod q.
```

This is only a quotient analogue of CTF-C1. Its failure or success does not
settle full-modulus CTF-C1.

For distinct profiles with
$\operatorname{Obs}_z(L)=\operatorname{Obs}_z(M)$, define

```math
\Delta v
=
v^{\mathrm{temp},[z]}(M)
-
v^{\mathrm{temp},[z]}(L),
\qquad
\Delta y=A^{-1}\Delta v\in\mathbb Z^u.
```

The open **Green no-crossing conjecture** is

```math
\Delta y\in
\mathbb Z_{>0}^u\cup\mathbb Z_{<0}^u.
```

For a cyclic interval $I=[s,t)$, let

```math
A_I=\prod_{r\in I}2^{a_r+1},
\qquad
B_I=3^{|I|}.
```

Define the interval contraction $\Theta_I$ by eliminating the interior
variables from a source-response equation $Ay=v$:

```math
\Theta_I(v)=A_Iy_t-B_Iy_s.
```

This definition is independent of the chosen solution on the interval.

## New proved interfaces

### CTF-R13c — rational-Catalan cardinality and entropy

Under the hypotheses above,

```math
\boxed{
\#\operatorname{Legal}(a)
=
\frac1u\binom{n-1}{u-1}
=
\frac1n\binom nu.}
```

The count includes the zero profile. It follows from the legal-profile
bijection with cyclic classes of weak $u$-compositions of $z$; coprimality
makes the rotation action free.

For $\theta_n=u/n$ bounded away from $0$ and $1$,

```math
\log_2\#\operatorname{Legal}(a)
=
n\operatorname{Ent}_2(\theta_n)
-\frac32\log_2n
-\frac12\log_2\!\bigl(2\pi\theta_n(1-\theta_n)\bigr)
+O(n^{-1}),
```

where

```math
\operatorname{Ent}_2(\theta)
=
-\theta\log_2\theta
-(1-\theta)\log_2(1-\theta).
```

Using the imported bound
$10^{-3}n^{-13.3}2^n<D<2^n$ gives, for each fixed positive integer $m$,

```math
\log_2
\frac{\#\operatorname{Legal}(a)^m}{D}
=
n\bigl(m\operatorname{Ent}_2(\theta_n)-1\bigr)
+O(\log n).
```

At

```math
\theta_*=\frac1{\log_2 3},
\qquad
\operatorname{Ent}_2(\theta_*)
=0.9499555271883304\ldots,
```

the unary exponent is
$-0.0500444728116696\ldots$ and the binary exponent is
$0.8999110543766609\ldots$. If merely $\theta_n\to\theta_*$, the unary
statement has an $o(n)$ remainder; the displayed $O(\log n)$ remainder at
the limiting entropy requires $|u-\theta_*n|=O(1)$.

These are exact cardinality and asymptotic budgets. They prove no
equidistribution, independence, collision, or obstruction-zero existence
claim.

### Exact charged interval identities

For consecutive children
$I_{\mathrm L}=[s,m)$ and $I_{\mathrm R}=[m,t)$,

```math
\boxed{
\Theta_{I_{\mathrm L}I_{\mathrm R}}(v)
=
B_{I_{\mathrm R}}\Theta_{I_{\mathrm L}}(v)
+
A_{I_{\mathrm L}}\Theta_{I_{\mathrm R}}(v).}
```

For a full-period same-class difference $\Delta v=A\Delta y$,

```math
\boxed{
\Theta_{\mathrm{root}}(\Delta v)=D\Delta y_s.}
```

Consequently the two root-child charges obey

```math
\boxed{
B_{I_{\mathrm R}}\Theta_{I_{\mathrm L}}(\Delta v)
+
A_{I_{\mathrm L}}\Theta_{I_{\mathrm R}}(\Delta v)
=
D\Delta y_s.}
```

The child residues therefore cancel modulo $D$ only after the displayed
weights; neither child need be neutral. These are exact linear identities,
not empirical conjectures. The full-zero specialization replaces
$\Delta y$ by its positive integral response, but positivity is an
additional hypothesis.

The exact ideal expansion also remains

```math
v^{\mathrm{temp},[z]}(L)
=
2^z\mathbf1
-
\sum_{(t,h)\in\operatorname{Ideal}(L)}
2^{z-h}e_t.
```

## Computation snapshot

### Computation 0 — exact incidence budget

**Computed.** CTF-R13c was applied exactly to the ten complete E15 rows.
Every legal count, positive count, denominator, and number of proper
within-profile cap-depth comparisons was independently reconstructed with
integer arithmetic. The three uniform-residue expectations below were then
calculated only as comparison baselines.

**Data stats.**

| $(n,u)$ | $D$ | legal including zero | positive | proper-depth pairs |
|---|---:|---:|---:|---:|
| $(5,3)$ | 5 | 2 | 1 | 0 |
| $(7,4)$ | 47 | 5 | 4 | 1 |
| $(8,5)$ | 13 | 7 | 6 | 1 |
| $(12,7)$ | 1,909 | 66 | 65 | 63 |
| $(13,8)$ | 1,631 | 99 | 98 | 102 |
| $(18,11)$ | 84,997 | 1,768 | 1,767 | 3,990 |
| $(21,13)$ | 502,829 | 9,690 | 9,689 | 27,400 |
| $(23,14)$ | 3,605,639 | 35,530 | 35,529 | 130,495 |
| $(27,17)$ | 5,077,565 | 312,455 | 312,454 | 1,356,035 |
| $(29,18)$ | 149,450,423 | 1,193,010 | 1,193,009 | 5,965,656 |

Across these rows, the uniform baselines are:

| event | baseline mean | observed in E15 |
|---|---:|---:|
| positive full-zero profiles | $0.9602104285\ldots$ | 0 |
| full raw proper-cap collisions | $0.6383473305\ldots$ | 0 |
| positive--positive full same-class pairs | $14667.2829553\ldots$ | 5,261 |

**Specific cases.** The unary full-modulus predicates have below-one
aggregate exposure, whereas the binary same-class predicate has substantial
exposure. The largest complete language, row $(29,18)$, contains 1,193,009
positive profiles but only 117 same-class pairs; row $(23,14)$ contains
35,529 positive profiles and no same-class pair.

**Boundary and authority.** The counts are exact on these ten complete
legal lattices. The three means assume independent uniform residues and are
neither probability theorems nor $p$-values.

### Computation 1 — factor-conditioned cap incidence

**Computed.** An exhaustive exact-integer scan consumed all 1,552,622
positive profiles on the ten E15 rows. It tested every projected-zero
profile in all 13 proper prime-power panels, the full divisor ladder

```math
5,\ 71,\ 355,\ 14303,\ 71515,\ 1015513
```

on row $(27,17)$, all requested largest-factor projected zeros and
largest-factor raw-cap collisions, and all coordinatewise
inclusion-minimal projected-zero ideals. For every conditioned profile it
recorded proper raw-cap zeros, repeated raw residues, repeated normalized
states, and the complementary residue modulo $D/q$.

**Data stats — proper prime-power panels.**

| row | $q$ | projected zero | projected descent holds | $q$-cap-primitive |
|---|---:|---:|---:|---:|
| $(12,7)$ | 23 | 2 | 0 | 2 |
| $(12,7)$ | 83 | 0 | 0 | 0 |
| $(13,8)$ | 7 | 15 | 1 | 14 |
| $(13,8)$ | 233 | 0 | 0 | 0 |
| $(18,11)$ | 11 | 162 | 19 | 143 |
| $(18,11)$ | 7,727 | 0 | 0 | 0 |
| $(23,14)$ | 79 | 453 | 5 | 448 |
| $(23,14)$ | 45,641 | 2 | 0 | 2 |
| $(27,17)$ | 5 | 61,347 | 35,418 | 25,929 |
| $(27,17)$ | 71 | 4,260 | 85 | 4,175 |
| $(27,17)$ | 14,303 | 23 | 0 | 23 |
| $(29,18)$ | 137 | 8,676 | 99 | 8,577 |
| $(29,18)$ | 1,090,879 | 3 | 0 | 3 |
| **total** |  | **74,943** | **35,627** | **39,316** |

Thus 39,316 of the 74,943 profile-modulus records are exact
counterexamples to the projected descent predicate.

**Data stats — row $(27,17)$ divisor ladder.**

| $q$ | projected zero | projected descent holds | $q$-cap-primitive |
|---:|---:|---:|---:|
| 5 | 61,347 | 35,418 | 25,929 |
| 71 | 4,260 | 85 | 4,175 |
| 355 | 843 | 0 | 843 |
| 14,303 | 23 | 0 | 23 |
| 71,515 | 5 | 0 | 5 |
| 1,015,513 | 2 | 0 | 2 |

There are 277 coordinatewise inclusion-minimal projected-zero records, all
$q$-cap-primitive:

```text
(12,7;23) 1; (13,8;7) 3; (18,11;11) 12;
(23,14;79) 38; (23,14;45641) 2;
(27,17;5) 15; (27,17;71) 62; (27,17;355) 45;
(27,17;14303) 10; (27,17;71515) 5; (27,17;1015513) 1;
(29,18;137) 80; (29,18;1090879) 3.
```

**Specific cases.**

- On row $(12,7)$, the bridge
  $L=(0,0,1,2,0,0,1,0)$ is zero modulo 23, while neither proper cap
  character vanishes modulo 23.
- At $q=355$, all 843 projected-zero profiles are cap-primitive. Three
  profiles have a repeated proper raw-cap residue and eleven have a
  repeated normalized proper state. Their complementary obstruction
  residues modulo 14,303 occupy 833 values, none zero, with maximum
  multiplicity two.
- The 28 largest-factor projected zeros split $2/23/3$ over rows
  $(23,14)$, $(27,17)$, and $(29,18)$. All are cap-primitive. Their
  complementary residues are
  $\{6,37\}$,
  $\{61,73,90,95,126,139,152,163,179,196,206,213,213,234,244,262,
  268,285,286,299,314,320,340\}$, and
  $\{5,41,81\}$, respectively; none is zero.
- The 127 largest-factor raw-cap collisions split $2/1/10/113/1$ over
  rows $(12,7)$, $(13,8)$, $(23,14)$, $(27,17)$, and $(29,18)$.
  None lifts across the complementary factor. More precisely, the two
  $q=83$ collisions both have residual 2 modulo 23; the single $q=233$
  collision has residual 5 modulo 7; the ten $q=45641$ collisions split
  equally between residues 68 and 57 modulo 79; the 113 $q=14303$
  collisions occupy 23 residues modulo 355, led by
  $23:24$, $234:22$, $42:18$, and $189:16$; and the single
  $q=1090879$ collision has residual 118 modulo 137.
- One inclusion-minimal $q=11$ profile has a repeated raw-cap residue, but
  no proper cap zero.

**Boundary and authority.** The authoritative detached run completed in
71.299 seconds with an empty failure stream and exact gates satisfied.
These are complete proper-divisor results on the E15 universe. No nonzero
full-zero profile occurs, so this computation neither tests nor falsifies
full-modulus CTF-C1 or CTF-C2.

### Computation 2 — Green response, charged nodes, and first return

**Computed.** An exhaustive exact-integer reconstruction consumed all
5,261 unordered full same-class pairs from the authoritative E15 pair
catalog. It recomputed every integral response, Green sign predicate,
character quotient, standard-word interval contraction, internal child
composition, root identity, and common first-return refinement interval.
The pair population contains 1,019 equal-native-height pairs and 4,242
cross-height pairs.

**Data stats — Green order.**

| row | pairs | equal height | cross height | sign-definite | falsifiers |
|---|---:|---:|---:|---:|---:|
| $(21,13)$ | 2 | 0 | 2 | 2 | 0 |
| $(27,17)$ | 5,142 | 1,014 | 4,128 | 5,142 | 0 |
| $(29,18)$ | 117 | 5 | 112 | 117 | 0 |
| **total** | **5,261** | **1,019** | **4,242** | **5,261** | **0** |

**Data stats — charged tree and return records.**

| statistic | count |
|---|---:|
| common first-return refinement intervals | 14,447 |
| standard-node occurrences | 173,831 |
| internal-node occurrences | 84,285 |
| inactive integer-zero nodes | 34,157 |
| active integer-nonzero nodes | 139,674 |
| active integer-zero nodes | 0 |
| proper active neutral nodes modulo $D$ | 0 |
| pairs with both root children active and nonneutral | 5,261 |

All 173,831 interval identities, 84,285 child compositions, 5,261 root
identities, and 14,447 common-refinement interval contractions pass. Each
first-return record retains its exact dyadic and ternary coefficients,
source difference, and boundary responses. After orienting $\Delta y$
positively, the root-child charge signs are

```text
"++": 3,515; "+-": 1,083; "-+": 663; "--": 0.
```

**Specific cases.**

- Under the frozen catalog orientation, 871 responses are positive and
  4,390 negative. Every response has full cyclic support and no zero
  coordinate.
- The global minimum coordinate magnitude is 896; the global maximum is
  140,544. The maximum exact within-pair condition ratio is $33/14$ and
  occurs on four row-$(29,18)$ pairs.
- Every common first-return refinement covers the full cyclic period and
  passes its contraction identity.
- A post-run diagnostic oriented each internal response positively,
  divided the boundary triple
  $(\Delta y_s,\Delta y_m,\Delta y_t)$ by its common gcd, and paired it
  with node shape $(u_I,z_I)$:

| node shape | occurrences | distinct primitive boundary signatures | maximum multiplicity |
|---|---:|---:|---:|
| $(2,1)$ | 36,823 | 1,372 | 8,131 |
| $(3,2)$ | 15,900 | 1,107 | 600 |
| $(5,3)$ | 15,781 | 1,508 | 600 |
| $(7,4)$ | 5,142 | 43 | 580 |
| $(8,5)$ | 119 | 28 | 14 |
| $(12,7)$ | 5,142 | 500 | 83 |
| $(13,8)$ | 119 | 12 | 40 |
| $(17,10)$ | 5,142 | 187 | 437 |
| $(18,11)$ | 117 | 2 | 112 |
| **total** | **84,285** | **4,759** | **8,131** |

The simplest shape-plus-primitive-boundary normalization therefore does not
collapse these nodes to a tiny universal family.

**Boundary and authority.** The exact absence of a Green falsifier is
restricted to the complete E15 same-class catalog; those pairs were already
the evidence from which the conjecture arose, so this is a verified census
rather than an independent test. The charged records prove no finite
kernel, bounded normalized interval, cone theorem, compressed grammar, or
universal no-crossing theorem. The authoritative run has an empty failure
stream and passes all exact reconstruction gates.

### Computation 3 — targeted next-row Green sample

**Computed.** On

```math
(n,u,z)=(31,19,12),
\qquad
D=985222181
=19\cdot23\cdot2254513,
```

weak compositions were drawn by exact uniform stars and bars with seed
20260730, rotated to their unique coprime cycle-lemma root, validated, and
deduplicated. This gives a uniform sample without replacement from the
positive legal profiles. The stopping rule was the first Green falsifier,
250 neutral pairs, or 1,000,000 distinct accepted profiles.

**Data stats.**

| statistic | value |
|---|---:|
| complete legal language including zero | 4,552,275 |
| draws consumed | 1,129,076 |
| distinct positive profiles accepted | 1,000,000 |
| fraction of the positive language | $500000/2276137=0.2196704328\ldots$ |
| duplicate rooted-profile draws rejected | 129,076 |
| zero-profile draws rejected | 0 |
| occupied obstruction residues | 1,000,000 |
| repeated obstruction residues | 0 |
| neutral pairs | 0 |
| Green predicates exercised | 0 |
| validation failures | 0 |
| elapsed seconds | 57.482 |

The independent uniform-residue birthday baseline at one million profiles is
$507.499231790\ldots$ same-class pairs; the observed count is zero.

**Specific cases.**

- Every one of the million accepted profiles has a distinct full
  obstruction residue. Both the neutral-pair and falsifier records are
  empty. The 129,076 duplicate draws are repeats of already accepted
  profiles before deduplication, not repeated obstruction residues among
  the million accepted profiles.
- Proper-factor collisions are abundant:

| modulus | occupied buckets | repeated buckets | unordered collision pairs | bucket-size range |
|---:|---:|---:|---:|---:|
| 19 | 19 | 19 | 26,315,622,243 | 52,320--53,033 |
| 23 | 23 | 23 | 21,739,009,491 | 43,194--43,922 |
| 437 | 437 | 437 | 1,144,019,000 | 2,185--2,421 |
| 2,254,513 | 811,088 | 163,892 | 216,674 | 1--6 |
| $D$ | 1,000,000 | 0 | 0 | 1 |

- The million full residues are not coarsely spaced: the minimum cyclic
  gap is one, attained 2,655 times; the unique maximum gap is 13,962; the
  wrap gap is 1,287; the median gap is 690; and 7,139 distinct gap sizes
  occur.
- The canonical rooted weight is

  ```math
  \omega_t
  :=
  2^{t+\lfloor tz/u\rfloor}3^{u-1-t}.
  ```

  Among the sampled profiles, 1,449,159 legal coordinate covers have both
  endpoints present. All satisfy

  ```math
  \operatorname{Char}_a
  \left(v^{\mathrm{temp},[12]}(L+e_t)\right)
  \equiv
  \operatorname{Char}_a
  \left(v^{\mathrm{temp},[12]}(L)\right)
  -
  \omega_t2^{12-L_t-1}
  \pmod D
  ```

  where $e_t$ is the $t$th standard basis vector. The identity holds
  across 97 phase-height classes, with zero failures. Least nonnegative
  residues decrease on 786,100 covers and increase on 663,059, so ordinary
  modular monotonicity does not explain the separation.

**Boundary and authority.** This is one deterministic, preregistered,
uniform-without-replacement sample covering about $21.97\%$ of one finite
positive language. Because no residue repeats, it supplies no new response:
Green no-crossing was not exercised and therefore was neither supported nor
falsified by this sample. It does not prove injectivity on the remaining
3,552,274 positive profiles or on any other row. The detached run reached
its profile cap with empty failure and falsifier streams. Independent exact
replay reproduced the sampled profiles, and the factor-projection, cyclic-gap,
and cover-law diagnostics were independently audited against the durable
million-profile record.

## Evidence boundary

The rapid cycle establishes the exact legal-language count and charged
linear identities, and it exactly refutes the projected cap-descent
analogue on 39,316 finite profile-modulus records. It does not refute
full-modulus CTF-C1 or CTF-C2.

There is still no nonzero full-zero profile, no full raw proper-cap
collision, and no independently sampled same-class pair beyond E15. The
5,261 E15 responses support Green no-crossing only finitely; the row-31
sample did not exercise it. Proper-divisor zeros, normalized-state
collisions, raw collisions modulo $q$, and full-modulus equalities must
remain distinct.
